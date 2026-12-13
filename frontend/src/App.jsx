
import { useEffect, useState } from 'react'
import API from './api'
import Auth from './Auth'
import Booking from './Booking'
import MyBookings from './MyBookings'
import AdminDashboard from './AdminDashboard'

function App() {
  const [search, setSearch] = useState('')
  const [events, setEvents] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const [showAuth, setShowAuth] = useState(false)
  const [selectedEvent, setSelectedEvent] = useState(null)
  const [showMyBookings, setShowMyBookings] = useState(false)
  const [showAdminDashboard, setShowAdminDashboard] = useState(false)

  const [isLoggedIn, setIsLoggedIn] = useState(
    !!localStorage.getItem('access_token')
  )

  useEffect(() => {
    fetchEvents()
  }, [])

  const fetchEvents = async () => {
    try {
      const response = await API.get('events/')
      setEvents(response.data)
      setError('')
    } catch (err) {
      console.error(err)
      setError('Unable to load events. Please check the backend server.')
    } finally {
      setLoading(false)
    }
  }

  const handleLogout = () => {
    localStorage.removeItem('access_token')
    localStorage.removeItem('refresh_token')
    setIsLoggedIn(false)
    setShowMyBookings(false)
    setShowAdminDashboard(false)
  }

  const filteredEvents = events.filter((event) =>
    event.name.toLowerCase().includes(search.toLowerCase()) ||
    event.venue.toLowerCase().includes(search.toLowerCase()) ||
    event.category.toLowerCase().includes(search.toLowerCase())
  )

  if (showAuth) {
    return (
      <Auth
        onLogin={() => {
          setIsLoggedIn(true)
          setShowAuth(false)
        }}
      />
    )
  }

  if (showMyBookings) {
    return (
      <MyBookings
        onBack={() => setShowMyBookings(false)}
      />
    )
  }

  if (showAdminDashboard) {
  return (
    <AdminDashboard
      onBack={() => setShowAdminDashboard(false)}
    />
  )
}

  return (
    <div className="min-h-screen bg-gray-100">
      <nav className="bg-indigo-700 text-white px-8 py-5 flex justify-between items-center">
        <h1 className="text-2xl font-bold">EventBook</h1>

        <div className="flex gap-6 items-center">
          <button onClick={() => setShowMyBookings(false)}>
            Home
          </button>

          <button
            onClick={() => {
              if (!isLoggedIn) {
                setShowAuth(true)
              } else {
                setShowMyBookings(true)
              }
            }}
          >
            My Bookings
          </button>

          <button
            onClick={() => {
            if (!isLoggedIn) {
              setShowAuth(true)
            } else {
              setShowAdminDashboard(true)
            }
          }}
        >
          Admin Dashboard
        </button>

          {isLoggedIn ? (
            <button
              onClick={handleLogout}
              className="bg-white text-indigo-700 px-5 py-2 rounded-lg font-semibold"
            >
              Logout
            </button>
          ) : (
            <button
              onClick={() => setShowAuth(true)}
              className="bg-white text-indigo-700 px-5 py-2 rounded-lg font-semibold"
            >
              Login / Register
            </button>
          )}
        </div>
      </nav>

      <main className="max-w-6xl mx-auto px-6 py-10">
        <section className="mb-10">
          <h2 className="text-4xl font-bold text-gray-800 mb-3">
            Discover Events
          </h2>

          <p className="text-gray-600 mb-6">
            Find and book your favourite events.
          </p>

          <input
            type="text"
            placeholder="Search by event, venue or category..."
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            className="w-full p-4 rounded-xl border border-gray-300 bg-white focus:outline-none focus:ring-2 focus:ring-indigo-500"
          />
        </section>

        <section>
          <h3 className="text-2xl font-bold text-gray-800 mb-6">
            Upcoming Events
          </h3>

          {loading && <p>Loading events...</p>}
          {error && <p className="text-red-600">{error}</p>}

          {!loading && !error && (
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
              {filteredEvents.map((event) => (
                <div
                  key={event.id}
                  className="bg-white rounded-xl shadow-md p-6"
                >
                  <span className="text-sm font-semibold text-indigo-600">
                    {event.category}
                  </span>

                  <h4 className="text-xl font-bold text-gray-800 mt-3 mb-4">
                    {event.name}
                  </h4>

                  <p className="text-gray-600 mb-2">
                    📍 {event.venue}
                  </p>

                  <p className="text-gray-600 mb-2">
                    📅 {new Date(event.date).toLocaleString()}
                  </p>

                  <p className="text-gray-600 mb-2">
                    🎟️ {event.available_tickets} seats available
                  </p>

                  <div className="flex justify-between items-center mt-6">
                    <span className="text-xl font-bold text-gray-800">
                      ₹{event.ticket_price}
                    </span>

                    <button
                      onClick={() => {
                        if (!isLoggedIn) {
                          setShowAuth(true)
                        } else {
                          setSelectedEvent(event)
                        }
                      }}
                      className="bg-indigo-600 text-white px-4 py-2 rounded-lg"
                    >
                      Book Now
                    </button>
                  </div>
                </div>
              ))}

              {filteredEvents.length === 0 && (
                <p className="text-gray-500">No events found.</p>
              )}
            </div>
          )}
        </section>
      </main>

      {selectedEvent && (
        <Booking
          event={selectedEvent}
          onClose={() => setSelectedEvent(null)}
          onSuccess={() => {
            setSelectedEvent(null)
            fetchEvents()
          }}
        />
      )}
    </div>
  )
}

export default App
