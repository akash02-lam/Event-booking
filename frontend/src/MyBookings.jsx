
import { useEffect, useState } from 'react'
import API from './api'

function MyBookings({ onBack }) {
  const [bookings, setBookings] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const [message, setMessage] = useState('')

  const fetchBookings = async () => {
    try {
      setError('')
      const response = await API.get('bookings/my-bookings/')
      setBookings(response.data)
    } catch (err) {
      setError(
        err.response?.data?.detail ||
        'Unable to load your bookings.'
      )
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    fetchBookings()
  }, [])

  const handleCancel = async (bookingId) => {
    const confirmed = window.confirm(
      'Are you sure you want to cancel this booking?'
    )

    if (!confirmed) return

    try {
      setError('')
      setMessage('')

      await API.post(`bookings/${bookingId}/cancel/`)

      setMessage('Booking cancelled successfully!')
      fetchBookings()
    } catch (err) {
      setError(
        err.response?.data?.error ||
        err.response?.data?.detail ||
        'Unable to cancel this booking.'
      )
    }
  }

  return (
    <div className="min-h-screen bg-gray-100">
      <div className="max-w-5xl mx-auto px-6 py-10">
        <button
          onClick={onBack}
          className="text-indigo-600 font-semibold mb-6"
        >
          ← Back to Events
        </button>

        <h2 className="text-3xl font-bold text-gray-800 mb-6">
          My Bookings
        </h2>

        {message && (
          <p className="text-green-600 mb-4">{message}</p>
        )}

        {error && (
          <p className="text-red-600 mb-4">{error}</p>
        )}

        {loading && <p>Loading bookings...</p>}

        {!loading && bookings.length === 0 && (
          <p className="text-gray-600">
            You haven't booked any events yet.
          </p>
        )}

        {!loading && bookings.map((booking) => (
          <div
            key={booking.id}
            className="bg-white rounded-xl shadow p-6 mb-5"
          >
            <h3 className="text-xl font-bold text-gray-800">
              {booking.event_name || `Event #${booking.event}`}
            </h3>

            <p className="text-gray-600 mt-2">
              Tickets: {booking.number_of_tickets}
            </p>

            <p className="text-gray-600">
              Total: ₹{booking.total_price}
            </p>

            <p className="text-gray-600">
              Status: {booking.status}
            </p>

            {booking.status === 'CONFIRMED' && (
              <button
                onClick={() => handleCancel(booking.id)}
                className="mt-4 bg-red-600 text-white px-4 py-2 rounded-lg hover:bg-red-700"
              >
                Cancel Booking
              </button>
            )}
          </div>
        ))}
      </div>
    </div>
  )
}

export default MyBookings
