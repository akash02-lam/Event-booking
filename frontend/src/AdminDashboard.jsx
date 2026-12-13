
import { useEffect, useState } from 'react'
import API from './api'

const emptyForm = {
  name: '',
  description: '',
  date: '',
  venue: '',
  category: 'OTHER',
  total_tickets: '',
  available_tickets: '',
  ticket_price: '',
}

function AdminDashboard({ onBack }) {
  const [events, setEvents] = useState([])
  const [form, setForm] = useState(emptyForm)
  const [editingId, setEditingId] = useState(null)
  const [seats, setSeats] = useState({})
  const [message, setMessage] = useState('')
  const [error, setError] = useState('')

  const fetchEvents = async () => {
    try {
      const response = await API.get('events/')
      setEvents(response.data)
    } catch (err) {
      setError('Unable to load events. Check your admin login.')
    }
  }

  useEffect(() => {
    fetchEvents()
  }, [])

  const handleChange = (e) => {
    setForm({
      ...form,
      [e.target.name]: e.target.value,
    })
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    setMessage('')
    setError('')

    const data = {
      ...form,
      total_tickets: Number(form.total_tickets),
      available_tickets: Number(form.available_tickets),
      ticket_price: Number(form.ticket_price),
      date: new Date(form.date).toISOString(),
    }

    try {
      if (editingId) {
        await API.put(`events/${editingId}/`, data)
        setMessage('Event updated successfully!')
      } else {
        await API.post('events/', data)
        setMessage('Event created successfully!')
      }

      setForm(emptyForm)
      setEditingId(null)
      fetchEvents()
    } catch (err) {
      setError(
        JSON.stringify(err.response?.data || 'Unable to save event.')
      )
    }
  }

  const handleEdit = (event) => {
    setEditingId(event.id)

    setForm({
      name: event.name,
      description: event.description,
      date: new Date(event.date).toISOString().slice(0, 16),
      venue: event.venue,
      category: event.category,
      total_tickets: event.total_tickets,
      available_tickets: event.available_tickets,
      ticket_price: event.ticket_price,
    })

    setMessage('')
    setError('')
    window.scrollTo({ top: 0, behavior: 'smooth' })
  }

  const handleDelete = async (id) => {
    if (!window.confirm('Are you sure you want to delete this event?')) {
      return
    }

    try {
      await API.delete(`events/${id}/`)
      setMessage('Event deleted successfully!')
      fetchEvents()
    } catch (err) {
      setError(
        err.response?.data?.detail || 'Unable to delete event.'
      )
    }
  }

  const handleAddSeats = async (id) => {
    const numberOfSeats = Number(seats[id])

    if (!Number.isInteger(numberOfSeats) || numberOfSeats <= 0) {
      setError('Enter a valid positive number of seats.')
      return
    }

    try {
      await API.post(`events/${id}/add-seats/`, {
        seats: numberOfSeats,
      })

      setMessage('Seats added successfully!')
      setSeats({ ...seats, [id]: '' })
      fetchEvents()
    } catch (err) {
      setError(
        err.response?.data?.detail || 'Unable to add seats.'
      )
    }
  }

  return (
    <div className="min-h-screen bg-gray-100">
      <div className="max-w-6xl mx-auto px-6 py-10">
        <button
          onClick={onBack}
          className="text-indigo-600 font-semibold mb-6"
        >
          ← Back to Events
        </button>

        <h1 className="text-3xl font-bold text-gray-800 mb-6">
          Admin Dashboard
        </h1>

        {message && (
          <p className="bg-green-100 text-green-700 p-3 rounded mb-4">
            {message}
          </p>
        )}

        {error && (
          <p className="bg-red-100 text-red-700 p-3 rounded mb-4">
            {error}
          </p>
        )}

        <form
          onSubmit={handleSubmit}
          className="bg-white rounded-xl shadow p-6 mb-10 space-y-4"
        >
          <h2 className="text-xl font-bold">
            {editingId ? 'Edit Event' : 'Create Event'}
          </h2>

          <input
            name="name"
            value={form.name}
            onChange={handleChange}
            placeholder="Event name"
            required
            className="w-full border p-3 rounded"
          />

          <textarea
            name="description"
            value={form.description}
            onChange={handleChange}
            placeholder="Description"
            required
            className="w-full border p-3 rounded"
          />

          <input
            type="datetime-local"
            name="date"
            value={form.date}
            onChange={handleChange}
            required
            className="w-full border p-3 rounded"
          />

          <input
            name="venue"
            value={form.venue}
            onChange={handleChange}
            placeholder="Venue"
            required
            className="w-full border p-3 rounded"
          />

          <select
            name="category"
            value={form.category}
            onChange={handleChange}
            className="w-full border p-3 rounded"
          >
            <option value="CONCERT">Concert</option>
            <option value="CONFERENCE">Conference</option>
            <option value="SPORTS">Sports</option>
            <option value="THEATRE">Theatre</option>
            <option value="OTHER">Other</option>
          </select>

          <input
            type="number"
            min="0"
            name="total_tickets"
            value={form.total_tickets}
            onChange={handleChange}
            placeholder="Total tickets"
            required
            className="w-full border p-3 rounded"
          />

          <input
            type="number"
            min="0"
            name="available_tickets"
            value={form.available_tickets}
            onChange={handleChange}
            placeholder="Available tickets"
            required
            className="w-full border p-3 rounded"
          />

          <input
            type="number"
            min="0"
            step="0.01"
            name="ticket_price"
            value={form.ticket_price}
            onChange={handleChange}
            placeholder="Ticket price"
            required
            className="w-full border p-3 rounded"
          />

          <div className="flex gap-3">
            <button
              type="submit"
              className="bg-indigo-600 text-white px-5 py-3 rounded-lg"
            >
              {editingId ? 'Update Event' : 'Create Event'}
            </button>

            {editingId && (
              <button
                type="button"
                onClick={() => {
                  setEditingId(null)
                  setForm(emptyForm)
                }}
                className="bg-gray-500 text-white px-5 py-3 rounded-lg"
              >
                Cancel Edit
              </button>
            )}
          </div>
        </form>

        <h2 className="text-2xl font-bold mb-5">Manage Events</h2>

        <div className="space-y-5">
          {events.map((event) => (
            <div
              key={event.id}
              className="bg-white rounded-xl shadow p-6"
            >
              <h3 className="text-xl font-bold">{event.name}</h3>
              <p className="text-gray-600">{event.venue}</p>
              <p className="text-gray-600">
                Available: {event.available_tickets} / {event.total_tickets}
              </p>

              <div className="flex flex-wrap gap-3 mt-4">
                <button
                  onClick={() => handleEdit(event)}
                  className="bg-blue-600 text-white px-4 py-2 rounded"
                >
                  Edit
                </button>

                <button
                  onClick={() => handleDelete(event.id)}
                  className="bg-red-600 text-white px-4 py-2 rounded"
                >
                  Delete
                </button>

                <input
                  type="number"
                  min="1"
                  placeholder="Number of seats"
                  value={seats[event.id] || ''}
                  onChange={(e) =>
                    setSeats({
                      ...seats,
                      [event.id]: e.target.value,
                    })
                  }
                  className="border p-2 rounded w-40"
                />

                <button
                  onClick={() => handleAddSeats(event.id)}
                  className="bg-green-600 text-white px-4 py-2 rounded"
                >
                  Add Seats
                </button>
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  )
}

export default AdminDashboard
