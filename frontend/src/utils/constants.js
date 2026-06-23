export const SLIDER_CONFIG = {
  N:           { min: 0,   max: 140, step: 1,    unit: 'kg/ha',  label: 'Nitrogen (N)' },
  P:           { min: 5,   max: 145, step: 1,    unit: 'kg/ha',  label: 'Phosphorus (P)' },
  K:           { min: 5,   max: 205, step: 1,    unit: 'kg/ha',  label: 'Potassium (K)' },
  temperature: { min: 8,   max: 44,  step: 0.1,  unit: '°C',     label: 'Temperature' },
  humidity:    { min: 14,  max: 100, step: 0.1,  unit: '%',      label: 'Humidity' },
  ph:          { min: 3.5, max: 10,  step: 0.1,  unit: '',       label: 'Soil pH' },
  rainfall:    { min: 20,  max: 300, step: 1,    unit: 'mm',     label: 'Rainfall' },
};

export const CROP_CATEGORIES = ['All', 'Grain', 'Pulse', 'Fruit', 'Fiber', 'Beverage'];

export const CROP_EMOJIS = {
  rice: '🌾', maize: '🌽', chickpea: '🫘', kidneybeans: '🫘',
  pigeonpeas: '🫛', mothbeans: '🫘', mungbean: '🫛', blackgram: '🫘',
  lentil: '🫘', pomegranate: '🍎', banana: '🍌', mango: '🥭',
  grapes: '🍇', watermelon: '🍉', muskmelon: '🍈', apple: '🍎',
  orange: '🍊', papaya: '🍈', coconut: '🥥', cotton: '🧶',
  jute: '🌿', coffee: '☕',
};

export const SOIL_TYPES = ['Sandy', 'Loamy', 'Black', 'Red', 'Clayey'];

export const CROP_TYPES = [
  'Maize', 'Sugarcane', 'Cotton', 'Tobacco', 'Paddy',
  'Barley', 'Wheat', 'Millets', 'Oil seeds', 'Pulses', 'Ground Nuts'
];
