async function enviar() {
  const texto = document.getElementById("comando").value;

  const resp = await fetch("http://127.0.0.1:8000/jarvis/comando", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ texto, usuario_id: "javi" })
  });

  const data = await resp.json();
  document.getElementById("respuesta").innerText = data.respuesta;
}
