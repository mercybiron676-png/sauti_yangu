function HowItWorks() {
  const steps = [
    ['Dial the code', 'On any phone, dial the Sauti Yangu USSD code. No data or smartphone needed.'],
    ['Choose your language', 'Pick English or Kiswahili.'],
    ['Pick what you need', 'Get help near you, emergency numbers, or safety tips.'],
    ['Get the contacts', 'You see the phone numbers of verified services you can call.'],
  ]
  return (
    <div>
      <h2>How It Works</h2>
      <p>Four simple steps, on the phone or on this website.</p>
      <ol className="list-group list-group-numbered mb-4">
        {steps.map(([title, text]) => (
          <li className="list-group-item" key={title}>
            <strong>{title}.</strong> {text}
          </li>
        ))}
      </ol>
      <div className="alert alert-info">
        Your privacy: we do not store your phone number, and we never ask for your name.
      </div>
    </div>
  )
}

export default HowItWorks