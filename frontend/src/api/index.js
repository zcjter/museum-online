import axios from 'axios'

const api = axios.create({
  baseURL: '/api',
  timeout: 10000
})

export const museumApi = {
  getAll: (keyword) => api.get('/museums', { params: { keyword } }),
  getById: (id) => api.get(`/museums/${id}`),
  create: (data) => api.post('/museums', data),
  update: (id, data) => api.put(`/museums/${id}`, data),
  delete: (id) => api.delete(`/museums/${id}`)
}

export const artifactApi = {
  getByMuseum: (museumId) => api.get(`/museums/${museumId}/artifacts`),
  getById: (id) => api.get(`/artifact/${id}`),
  create: (museumId, data) => api.post(`/museums/${museumId}/artifacts`, data),
  update: (id, data) => api.put(`/artifacts/${id}`, data),
  delete: (id) => api.delete(`/artifacts/${id}`)
}

export const activityApi = {
  getByMuseum: (museumId) => api.get(`/museums/${museumId}/activities`),
  create: (museumId, data) => api.post(`/museums/${museumId}/activities`, data),
  update: (id, data) => api.put(`/activities/${id}`, data),
  delete: (id) => api.delete(`/activities/${id}`)
}

export const authApi = {
  login: (data) => api.post('/login', data),
  register: (data) => api.post('/register', data)
}

export const reviewApi = {
  getByArtifact: (artifactId) => api.get(`/artifacts/${artifactId}/reviews`),
  create: (artifactId, data) => api.post(`/artifacts/${artifactId}/reviews`, data),
  delete: (id) => api.delete(`/reviews/${id}`)
}

export const categoryApi = {
  getAll: () => api.get('/categories'),
  create: (data) => api.post('/categories', data),
  delete: (id) => api.delete(`/categories/${id}`)
}

export const newsApi = {
  getByMuseum: (museumId) => api.get(`/museums/${museumId}/news`),
  create: (museumId, data) => api.post(`/museums/${museumId}/news`, data),
  delete: (id) => api.delete(`/news/${id}`)
}

export const ratingApi = {
  getByMuseum: (museumId) => api.get(`/museums/${museumId}/ratings`),
  create: (museumId, data) => api.post(`/museums/${museumId}/ratings`, data),
  delete: (id) => api.delete(`/ratings/${id}`)
}

export const appointmentApi = {
  getByMuseum: (museumId) => api.get(`/museums/${museumId}/appointments`),
  getAll: () => api.get('/appointments'),
  getPending: () => api.get('/appointments/pending'),
  getUserAppointments: (userId) => api.get(`/appointments/user/${userId}`),
  create: (museumId, data) => api.post(`/museums/${museumId}/appointments`, data),
  review: (id, data) => api.post(`/appointments/${id}/review`, data),
  update: (id, data) => api.put(`/appointments/${id}`, data),
  delete: (id) => api.delete(`/appointments/${id}`)
}

export default api