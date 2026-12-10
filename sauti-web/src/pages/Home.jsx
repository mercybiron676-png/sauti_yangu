import { Link } from 'react-router-dom'

function Home() {
  return (
    <div>
      <section className="hero">
        <div className="hero-text">
          <h1>Sauti Yangu (My Voice)</h1>
          <p>
            Free, private help for women facing gender-based violence in Kisii and nearby
            counties, by website or by phone, in English and Kiswahili.
          </p>
          <Link to="/services" className="hero-btn solid">Find Help</Link>
          <Link to="/how-it-works" className="hero-btn outline">How It Works</Link>
        </div>
      </section>

      <div className="danger-bar">
        <i className="bi bi-telephone-fill"></i>
        <span><strong>In danger now?</strong> Call the national GBV helpline: <strong>1195</strong></span>
      </div>

      <div className="info-cards">
        <div className="info-card">
          <i className="bi bi-telephone-fill"></i>
          <div>
            <h5>No data needed</h5>
            <p>Use a simple USSD menu on any phone, even without a smartphone or internet.</p>
          </div>
        </div>
        <div className="info-card">
          <i className="bi bi-globe2"></i>
          <div>
            <h5>Two languages</h5>
            <p>Everything is available in English and Kiswahili.</p>
          </div>
        </div>
        <div className="info-card">
          <i className="bi bi-lock-fill"></i>
          <div>
            <h5>Private by design</h5>
            <p>We do not save your phone number or personal name.</p>
          </div>
        </div>
      </div>
    </div>
  )
}

export default Home