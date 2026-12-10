import { useEffect, useState } from 'react'
import { getResources } from '../api'

function Services() {
  const [resources, setResources] = useState([])
  const [error, setError] = useState('')
  const [search, setSearch] = useState('')
  const [type, setType] = useState('')

  useEffect(() => {
    getResources()
      .then(setResources)
      .catch(() => setError('Could not load services.'))
  }, [])

  const shown = resources.filter(r =>
    (!type || r.type === type) &&
    `${r.name} ${r.county} ${r.town}`.toLowerCase().includes(search.toLowerCase())
  )

  return (
    <div>
      <h2>Services</h2>
      <div className="row mb-4">
        <div className="col-md-4 mb-2"><div className="card h-100"><div className="card-body">
          <h5>Help directory</h5><p>Shelters, clinics, legal aid, hotlines and counselling.</p>
        </div></div></div>
        <div className="col-md-4 mb-2"><div className="card h-100"><div className="card-body">
          <h5>USSD menu</h5><p>Get the same information on any phone, with no data.</p>
        </div></div></div>
        <div className="col-md-4 mb-2"><div className="card h-100"><div className="card-body">
          <h5>Safety tips</h5><p>Simple steps to stay safe, in English and Kiswahili.</p>
        </div></div></div>
      </div>

      <h4>Find help</h4>
      <div className="row g-2 mb-3">
        <div className="col-md-8">
          <input className="form-control" placeholder="Search by name or place"
            value={search} onChange={e => setSearch(e.target.value)} />
        </div>
        <div className="col-md-4">
          <select className="form-select" value={type} onChange={e => setType(e.target.value)}>
            <option value="">All types</option>
            <option value="shelter">Shelter</option>
            <option value="clinic">Clinic / Hospital</option>
            <option value="legal">Legal Aid</option>
            <option value="hotline">Hotline</option>
            <option value="police">Police Gender Desk</option>
            <option value="counseling">Counseling</option>
          </select>
        </div>
      </div>
      {error && <div className="alert alert-warning">{error}</div>}
      <div className="row">
        {shown.map(r => (
          <div className="col-md-4 mb-3" key={r.id}>
            <div className="card h-100"><div className="card-body">
              <h5 className="card-title">{r.name}</h5>
              <p className="card-text">{r.type} · {r.county}{r.town && `, ${r.town}`}</p>
              <a href={`tel:${r.phone}`} className="btn btn-primary">Call {r.phone}</a>
            </div></div>
          </div>
        ))}
      </div>

      <h4 className="mt-4">Safety tips / Vidokezo vya usalama</h4>
      <div className="row">
        <div className="col-md-6">
          <ul>
            <li>Go to a safe place if you can.</li>
            <li>Call the helpline: 1195.</li>
            <li>Keep any evidence, such as messages and photos.</li>
            <li>Tell someone you trust. It is not your fault.</li>
          </ul>
        </div>
        <div className="col-md-6">
          <ul>
            <li>Nenda mahali salama ikiwezekana.</li>
            <li>Piga nambari ya msaada: 1195.</li>
            <li>Hifadhi ushahidi, kama ujumbe na picha.</li>
            <li>Mwambie mtu unayemwamini. Si kosa lako.</li>
          </ul>
        </div>
      </div>
    </div>
  )
}

export default Services