// Sonido suave del despegue, generado en el momento. Sube y baja de a
// poco para no asustar.

let contexto;

export function sonarDespegue(segundos) {
  const Contexto = window.AudioContext || window.webkitAudioContext;
  if (!Contexto) return;
  contexto ||= new Contexto();
  contexto.resume();

  const muestras = contexto.createBuffer(1, contexto.sampleRate * segundos, contexto.sampleRate);
  const datos = muestras.getChannelData(0);
  let ultimo = 0;
  for (let i = 0; i < datos.length; i++) {
    ultimo = (ultimo + 0.02 * (Math.random() * 2 - 1)) / 1.02;
    datos[i] = ultimo * 3;
  }

  const ruido = contexto.createBufferSource();
  ruido.buffer = muestras;
  const filtro = contexto.createBiquadFilter();
  filtro.type = "lowpass";
  filtro.frequency.value = 350;
  const volumen = contexto.createGain();
  const ahora = contexto.currentTime;
  volumen.gain.setValueAtTime(0, ahora);
  volumen.gain.linearRampToValueAtTime(0.25, ahora + segundos * 0.4);
  volumen.gain.linearRampToValueAtTime(0, ahora + segundos);
  ruido.connect(filtro).connect(volumen).connect(contexto.destination);
  ruido.start();
}
