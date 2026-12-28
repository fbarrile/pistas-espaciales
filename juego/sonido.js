// Sonido del despegue, generado en el momento. Crece de a poco, sin golpes
// ni cambios bruscos, y se aleja cuando el cohete sale del cuadro.

let contexto;

// Arma el sonido en cualquier contexto de audio, a partir de `inicio`.
export function armarSonido(ctx, segundos, inicio) {
  const muestras = ctx.createBuffer(1, Math.ceil(ctx.sampleRate * segundos), ctx.sampleRate);
  const datos = muestras.getChannelData(0);
  for (let i = 0; i < datos.length; i++) datos[i] = Math.random() * 2 - 1;

  const volumen = ctx.createGain();
  volumen.gain.setValueAtTime(0, inicio);
  volumen.gain.linearRampToValueAtTime(0.8, inicio + segundos * 0.2);
  volumen.gain.linearRampToValueAtTime(1.7, inicio + segundos * 0.45);
  volumen.gain.linearRampToValueAtTime(1.1, inicio + segundos * 0.7);
  volumen.gain.linearRampToValueAtTime(0, inicio + segundos);
  volumen.connect(ctx.destination);

  // Dos capas: el rugido grave y un aire más agudo, que es lo que se
  // escucha en los parlantes chicos de una tablet.
  const capas = [
    { corte: 220, nivel: 0.9 },
    { corte: 750, nivel: 0.3 },
  ];
  for (const { corte, nivel } of capas) {
    const ruido = ctx.createBufferSource();
    ruido.buffer = muestras;
    const filtro = ctx.createBiquadFilter();
    filtro.type = "lowpass";
    filtro.Q.value = 0.5;
    filtro.frequency.setValueAtTime(corte, inicio);
    // Al alejarse, se apaga primero lo más agudo.
    filtro.frequency.setValueAtTime(corte, inicio + segundos * 0.6);
    filtro.frequency.linearRampToValueAtTime(corte * 0.45, inicio + segundos);
    const ganancia = ctx.createGain();
    ganancia.gain.value = nivel;
    ruido.connect(filtro).connect(ganancia).connect(volumen);
    ruido.start(inicio);
  }
}

// Hay que llamarla dentro de un toque: algunos navegadores solo dejan
// activar el audio en ese momento.
export function prepararSonido() {
  const Contexto = window.AudioContext || window.webkitAudioContext;
  if (!Contexto) return;
  // En iPad y iPhone, el modo silencio apaga este sonido pero no la voz.
  // "playback" pide que se escuche igual: el adulto ya lo puede apagar.
  try { if (navigator.audioSession) navigator.audioSession.type = "playback"; } catch { /* no se puede cambiar */ }
  // Safari puede dejar el audio interrumpido después de una voz o de
  // cambiar de app: en ese caso se arma de nuevo.
  if (contexto && contexto.state !== "running") {
    contexto.close().catch(() => {});
    contexto = null;
  }
  contexto ||= new Contexto();
  contexto.resume();
}

export function sonarDespegue(segundos) {
  if (!contexto) return;
  // Si el audio todavía no arrancó, su reloj está quieto: el sonido queda
  // pedido y empieza cuando arranque.
  contexto.resume();
  armarSonido(contexto, segundos, contexto.currentTime + 0.05);
}
