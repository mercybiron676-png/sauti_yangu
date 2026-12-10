import { useState } from 'react'
import { donate } from '../api'

function Donate() {
  const [phone, setPhone] = useState('')
  const [amount, setAmount] = useState(100)
  const [msg, setMsg] = useState('')

  const submit = async e => {
    e.preventDefault()
    setMsg('Sending request...')
    const data = await donate(phone, amount)
    setMsg(data.message || data.error)
  }

  return (
    <div style={{ maxWidth: 480 }}>
      <h2>Support Sauti Yangu</h2>
      <div className="alert alert-info">
        Help and reporting are always free. Donations are optional. We do not save your phone number.
      </div>
      <form onSubmit={submit}>
        <label className="form-label">M-Pesa number (2547XXXXXXXX)</label>
        <input className="form-control mb-3" value={phone}
          onChange={e => setPhone(e.target.value)} required />
        <label className="form-label">Amount (KES)</label>
        <input type="number" min="1" className="form-control mb-3" value={amount}
          onChange={e => setAmount(e.target.value)} required />
        <button className="btn btn-primary">Donate with M-Pesa</button>
      </form>
      {msg && <p className="mt-3">{msg}</p>}
    </div>
  )
}

export default Donate