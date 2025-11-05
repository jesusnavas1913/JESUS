document.addEventListener('DOMContentLoaded', () => {
  const form = document.getElementById('demoForm');
  const respuesta = document.getElementById('respuesta');

  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    const nombre = document.getElementById('nombre').value.trim();

    try {
      const res = await fetch('/api/submit', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ nombre })
      });

      const json = await res.json();
      respuesta.style.display = 'block';
      if (res.ok) {
        respuesta.textContent = json.mensaje || 'Enviado correctamente';
      } else {
        respuesta.textContent = json.error || 'Error en el servidor';
      }
    } catch (err) {
      respuesta.style.display = 'block';
      respuesta.textContent = 'Error de red: ' + err.message;
    }
  });
});
