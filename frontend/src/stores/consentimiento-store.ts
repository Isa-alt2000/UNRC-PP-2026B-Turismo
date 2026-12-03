import { create } from 'zustand'
import { createJSONStorage, persist } from 'zustand/middleware'

interface ConsentimientoState {
  /** null mientras la persona no elige; así el banner sigue apareciendo hasta que responda. */
  mejorarModelo: boolean | null
  decidir: (mejorarModelo: boolean) => void
}

/**
 * Permiso para guardar de forma anónima las respuestas y reentrenar los modelos.
 * Por ahora solo se recuerda la elección: todavía no se envía ni se guarda ningún dato.
 */
export const useConsentimientoStore = create<ConsentimientoState>()(
  persist(
    (set) => ({
      mejorarModelo: null,
      decidir: (mejorarModelo) => set({ mejorarModelo }),
    }),
    {
      name: 'consentimiento',
      // A diferencia del viaje, la elección se conserva entre visitas para no preguntar cada vez.
      storage: createJSONStorage(() => localStorage),
      partialize: ({ mejorarModelo }) => ({ mejorarModelo }),
    }
  )
)
