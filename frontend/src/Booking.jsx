
import { useState } from 'react'
import API from './api'

function Booking({ event, onClose, onSuccess }) {
  const [tickets, setTickets] = useState(1)
  const [message, setMessage] = useState('')
  const [error, setError] = useState('')
  const [loading, setLoading] = useState(false)

  const totalPrice = Number(event.ticket_price) * Number(tickets)

  const handleBooking = async (e) => {
    e.preventDefault()
    setMessage('')
    setError('')

    if (tickets < 1 || tickets > event.available_tickets) {
      setError('Please enter a valid number of tickets.')
      return
    }

    setLoading(true)

    try {
      await API.post('bookings/', {
        event: event.id,
        number_of_tickets: Number(tickets),
      })

      setMessage('Booking successful!')
      onSuccess()
    } catch (err) {
      setError(
        err.response?.data?.error ||
        err.response?.data?.detail ||
        'Booking failed. Please try again.'
      )
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="fixed inset-0 bg-black/50 flex items-center justify-center p-4">
      <div className="bg-white rounded-2xl p-8 w-full max-w-md">
        <h2 className="text-2xl font-bold mb-4">Book Tickets</h2>

        <h3 className="font-semibold text-lg">{event.name}</h3>
        <p className="text-gray-600 mt-2">{event.venue}</p>

        <form onSubmit={handleBooking} className="mt-6 space-y-4">
          <label className="block font-medium">
            Number of tickets
          </label>

          <input
            type="number"
            min="1"
            max={event.available_tickets}
            value={tickets}
            onChange={(e) => setTickets(Number(e.target.value))}
            className="w-full border rounded-lg p-3"
            required
          />

          <p className="font-semibold">
            Total price: ₹{totalPrice.toFixed(2)}
          </p>

          {message && (
            <p className="text-green-600">{message}</p>
          )}

          {error && (
            <p className="text-red-600">{error}</p>
          )}

          <div className="flex gap-3">
            <button
              type="submit"
              disabled={loading}
              className="flex-1 bg-indigo-600 text-white py-3 rounded-lg disabled:opacity-50"
            >
              {loading ? 'Booking...' : 'Confirm Booking'}
            </button>

            <button
              type="button"
              onClick={onClose}
              className="flex-1 bg-gray-200 py-3 rounded-lg"
            >
              Close
            </button>
          </div>
        </form>
      </div>
    </div>
  )
}

export default Booking
