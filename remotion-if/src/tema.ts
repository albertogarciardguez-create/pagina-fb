// Identidad visual de Impulso Fronterizo (noticiero). Un solo lugar para colores y tipografía.
export const C = {
  marino: '#0A1A33',
  marino2: '#10284D',
  panel: '#13305C',
  azul: '#2F6FE4',
  celeste: '#8CC4FF',
  blanco: '#F5F7FA',
  gris: '#A9B6C8',
  rojo: '#DC2626',
  rojo2: '#B91C1C',
  naranja: '#FF781D', // punto de la marca (mismo que las tarjetas de la página)
  verde: '#22C55E',
  amarillo: '#FACC15',
};

export const F = {
  titulo: 'Montserrat XB, sans-serif',
  semi: 'Montserrat SB, sans-serif',
  texto: 'Inter, sans-serif',
  textoSB: 'Inter SB, sans-serif',
};

export type Plantilla = 'general' | 'ultima' | 'clima' | 'economia' | 'movilidad' | 'reportaje';

// Etiqueta y color de acento de cada plantilla.
export const PLANTILLAS: Record<Plantilla, {etiqueta: string; acento: string; urgente?: boolean}> = {
  general: {etiqueta: 'NOTICIA', acento: C.azul},
  ultima: {etiqueta: 'ÚLTIMA HORA', acento: C.rojo, urgente: true},
  clima: {etiqueta: 'CLIMA', acento: '#38BDF8'},
  economia: {etiqueta: 'ECONOMÍA FRONTERIZA', acento: C.verde},
  movilidad: {etiqueta: 'MOVILIDAD FRONTERIZA', acento: C.amarillo},
  reportaje: {etiqueta: 'REPORTAJE', acento: C.celeste},
};

export const FPS = 30;
export const W = 1080;
export const H = 1920;
