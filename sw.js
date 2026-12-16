
// Service Worker - Disabled for now
// Cache issue ki wajah se har browser purana version dikha raha tha
// Abhi ke liye service worker unregister kar rahe hain

self.addEventListener('install', (e) => {
  self.skipWaiting();
});

self.addEventListener('activate', (e) => {
  e.waitUntil(
    caches.keys().then((names) => {
      return Promise.all(names.map(name => caches.delete(name)));
    }).then(() => {
      return self.clients.claim();
    }).then(() => {
      return self.registration.unregister();
    })
  );
});
