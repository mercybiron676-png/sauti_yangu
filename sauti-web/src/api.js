const API = 'https://sauti-yangu-backend.onrender.com/ussd'

export async function getResources() {
  const response = await fetch(`${API}/resources/`)
  if (!response.ok) throw new Error('Failed to load resources')
  return response.json()
}

export async function donate(phone, amount) {
  const res = await fetch(`${API}/donate/`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ phone, amount }),
  })
  return res.json()
}