function Contact() {
  return (
    <div>
      <h2>Contact Us</h2>
      <div className="alert alert-danger">
        This form is for general questions only. In danger or need urgent help? Call <strong>1195</strong>.
      </div>
      <div className="row">
        <div className="col-md-6">
          <form onSubmit={e => { e.preventDefault(); alert('Thank you. Form sending is not connected yet.') }}>
            <div className="mb-3">
              <label className="form-label">Your question or feedback</label>
              <textarea className="form-control" rows="5" required></textarea>
            </div>
            <div className="mb-3">
              <label className="form-label">Email (optional)</label>
              <input type="email" className="form-control" />
            </div>
            <button className="btn btn-primary">Send</button>
          </form>
        </div>
        <div className="col-md-6">
          <h5>Get in touch</h5>
          <p>Email: <em>mercybiron676@gmail.com</em></p>
          <p>Location: Kisii, Kenya</p>
        </div>
      </div>
    </div>
  )
}

export default Contact