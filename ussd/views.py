import json
from django.db.models import Q
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
from rest_framework.decorators import api_view
from rest_framework.response import Response
from . import mpesa
from .models import Resource, Report, Donation
from .serializers import ResourceSerializer

MENUS = {
    'en': {
        'main': "Welcome to Sauti Yangu\n1. Report GBV\n2. Seek Counselling\n3. Emergency Help\n4. Find Support Centre\n5. Learn About GBV",
        'incident': "What happened?\n1. Physical\n2. Sexual\n3. Emotional\n4. Other",
        'county': "Where did it happen?\n1. Kisii\n2. Nyamira\n3. Migori\n4. Homa Bay\n5. Other",
        'where': "Which county are you in?\n1. Kisii\n2. Nyamira\n3. Migori\n4. Homa Bay\n5. Other",
        'confirm': "Submit an anonymous report? We do not save your number.\n1. Yes\n2. No",
        'done': "Report saved. Case ID: {case}. Keep it safe. In danger? Call 1195 or 999.",
        'cancel': "Report cancelled. In danger? Call 1195.",
        'emergency': "Emergency help:\nGBV helpline: 1195\nPolice: 999 or 112\nGo to a safe place if you can.",
        'learn': "GBV is any harm done to someone because of their gender: physical, sexual, emotional or economic. It is never your fault. Call 1195 for help.",
        'none': "No services listed yet. Call 1195.",
        'none_county': "No services listed for {county} yet. Call 1195.",
        'invalid': "Invalid choice. Please dial again.",
    },
    'sw': {
        'main': "Karibu Sauti Yangu\n1. Ripoti Ukatili\n2. Pata Ushauri\n3. Msaada wa Dharura\n4. Tafuta Kituo cha Msaada\n5. Jifunze kuhusu Ukatili",
        'incident': "Nini kilitokea?\n1. Kimwili\n2. Kingono\n3. Kihisia\n4. Mengineyo",
        'county': "Ilitokea wapi?\n1. Kisii\n2. Nyamira\n3. Migori\n4. Homa Bay\n5. Pengine",
        'where': "Uko kaunti gani?\n1. Kisii\n2. Nyamira\n3. Migori\n4. Homa Bay\n5. Nyingine",
        'confirm': "Tuma ripoti bila jina? Hatuhifadhi nambari yako.\n1. Ndiyo\n2. Hapana",
        'done': "Ripoti imehifadhiwa. Nambari ya kesi: {case}. Ihifadhi. Hatarini? Piga 1195 au 999.",
        'cancel': "Ripoti imeghairiwa. Hatarini? Piga 1195.",
        'emergency': "Msaada wa dharura:\nNambari ya GBV: 1195\nPolisi: 999 au 112\nNenda mahali salama ikiwezekana.",
        'learn': "Ukatili wa kijinsia ni madhara yoyote kwa mtu kwa sababu ya jinsia yake: kimwili, kingono, kihisia au kiuchumi. Si kosa lako. Piga 1195.",
        'none': "Hakuna huduma bado. Piga 1195.",
        'none_county': "Hakuna huduma zilizoorodheshwa kwa {county} bado. Piga 1195.",
        'invalid': "Chaguo si sahihi. Piga tena.",
    },
}

INCIDENTS = {'1': 'physical', '2': 'sexual', '3': 'emotional', '4': 'other'}
COUNTIES = {'1': 'Kisii', '2': 'Nyamira', '3': 'Migori', '4': 'Homa Bay', '5': 'Other'}


def services_for(queryset, county_name):
    """Local services first, then national ones (like the 1195 helpline)."""
    condition = Q(county__iexact='National')
    if county_name != 'Other':
        condition |= Q(county__iexact=county_name)
    results = list(queryset.filter(condition))
    results.sort(key=lambda r: r.county.lower() == 'national')
    return results


def format_list(items, empty_text, limit=150):
    """Fit as many 'name: phone' lines as the USSD screen allows."""
    lines = []
    total = 0
    for r in items:
        line = f"{r.name}: {r.phone}"
        if total + len(line) + 1 > limit:
            break
        lines.append(line)
        total += len(line) + 1
    return "\n".join(lines) if lines else empty_text


def reply(text):
    return HttpResponse(text, content_type='text/plain')


@csrf_exempt
def ussd_callback(request):
    text = request.POST.get('text', '')
    parts = text.split('*') if text else []

    # Step 0: language
    if not parts:
        return reply("CON Karibu / Welcome\n1. English\n2. Kiswahili")

    lang = {'1': 'en', '2': 'sw'}.get(parts[0])
    if lang is None:
        return reply("END Invalid choice / Chaguo si sahihi")
    m = MENUS[lang]

    # Step 1: main menu
    if len(parts) == 1:
        return reply("CON " + m['main'])

    choice = parts[1]
    active = Resource.objects.filter(is_active=True)

    # 1. Report GBV (anonymous, 3 questions)
    if choice == '1':
        if len(parts) == 2:
            return reply("CON " + m['incident'])
        if parts[2] not in INCIDENTS:
            return reply("END " + m['invalid'])
        if len(parts) == 3:
            return reply("CON " + m['county'])
        if parts[3] not in COUNTIES:
            return reply("END " + m['invalid'])
        if len(parts) == 4:
            return reply("CON " + m['confirm'])
        if parts[4] == '1':
            report = Report.objects.create(
                incident_type=INCIDENTS[parts[2]],
                county=COUNTIES[parts[3]],
            )
            return reply("END " + m['done'].format(case=report.case_id))
        return reply("END " + m['cancel'])

    # 2. Counselling and 4. Support centres: ask for the county first
    if choice in ('2', '4'):
        if len(parts) == 2:
            return reply("CON " + m['where'])
        county_name = COUNTIES.get(parts[2])
        if county_name is None:
            return reply("END " + m['invalid'])

        if choice == '2':
            pool = active.filter(type='counselling')
        else:
            pool = active.exclude(type__in=['hotline', 'counselling'])

        items = services_for(pool, county_name)
        empty = m['none'] if county_name == 'Other' else m['none_county'].format(county=county_name)
        return reply("END " + format_list(items, empty))

    # 3. Emergency help
    if choice == '3':
        return reply("END " + m['emergency'])

    # 5. Learn about GBV
    if choice == '5':
        return reply("END " + m['learn'])

    return reply("END " + m['invalid'])


@api_view(['GET'])
def resource_list(request):
    resources = Resource.objects.filter(is_active=True)
    return Response(ResourceSerializer(resources, many=True).data)

```python
@api_view(['POST'])
def donate(request):
    phone = str(request.data.get('phone', '')).strip()

    try:
        amount = int(request.data.get('amount', 0))
    except (TypeError, ValueError):
        return Response(
            {'error': 'Please enter a valid donation amount.'},
            status=400
        )

    # Validate phone number
    if not (phone.startswith('254') and len(phone) == 12 and phone.isdigit()):
        return Response(
            {'error': 'Use the format 2547XXXXXXXX'},
            status=400
        )

    # Validate amount
    if amount < 1 or amount > 70000:
        return Response(
            {'error': 'Enter an amount between 1 and 70000.'},
            status=400
        )

    try:
        result = mpesa.stk_push(phone, amount)

        if result.get('ResponseCode') == '0':
            Donation.objects.create(
                checkout_request_id=result['CheckoutRequestID'],
                amount=amount
            )

            return Response({
                'success': True,
                'message': 'STK Push sent. Check your phone and enter your M-Pesa PIN.'
            })

        return Response({
            'success': False,
            'error': result.get(
                'errorMessage',
                result.get('ResponseDescription', 'Could not start payment.')
            )
        }, status=502)

    except Exception:
        import logging
        logging.exception("M-Pesa donation request failed")

        return Response({
            'success': False,
            'error': 'Payment service is temporarily unavailable. Please try again.'
        }, status=502)



@csrf_exempt
def mpesa_callback(request):
    try:
        data = json.loads(request.body)['Body']['stkCallback']
        donation = Donation.objects.get(checkout_request_id=data['CheckoutRequestID'])
        if data['ResultCode'] == 0:
            items = {i['Name']: i.get('Value') for i in data['CallbackMetadata']['Item']}
            donation.status = 'paid'
            donation.receipt = str(items.get('MpesaReceiptNumber', ''))
        else:
            donation.status = 'failed'
        donation.save()
    except Exception:
        pass
    return HttpResponse('OK')