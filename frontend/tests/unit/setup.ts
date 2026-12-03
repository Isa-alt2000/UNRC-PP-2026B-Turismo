import '@testing-library/jest-dom/vitest'

// Node 25+ define su propio localStorage, que sin --localstorage-file no funciona y tapa el de
// jsdom. Se reemplaza por uno en memoria, como el de un navegador.
if (typeof globalThis.localStorage?.setItem !== 'function') {
  const datos = new Map<string, string>()
  const memoria: Storage = {
    get length() {
      return datos.size
    },
    clear: () => datos.clear(),
    getItem: (clave) => datos.get(clave) ?? null,
    key: (i) => [...datos.keys()][i] ?? null,
    removeItem: (clave) => void datos.delete(clave),
    setItem: (clave, valor) => void datos.set(clave, String(valor)),
  }
  Object.defineProperty(globalThis, 'localStorage', { value: memoria, configurable: true })
}
