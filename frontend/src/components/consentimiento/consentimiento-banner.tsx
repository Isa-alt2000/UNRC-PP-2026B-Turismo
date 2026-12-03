import { useId, useState } from 'react'
import { ShieldCheck } from 'lucide-react'
import { Link } from 'react-router'
import { Button } from '@/components/ui'
import { useConsentimientoStore } from '@/stores'
import { OpcionesConsentimiento } from './opciones-consentimiento'

/**
 * Pide permiso para guardar las respuestas de forma anónima. Aparece hasta que la persona elige y
 * la opción de ayudar empieza apagada. Por ahora solo se recuerda la elección.
 */
export function ConsentimientoBanner() {
  const decidido = useConsentimientoStore((s) => s.mejorarModelo !== null)
  const decidir = useConsentimientoStore((s) => s.decidir)
  const [mejorarModelo, setMejorarModelo] = useState(false)
  const id = useId()

  if (decidido) return null

  return (
    <section
      className="consent"
      role="dialog"
      aria-modal="false"
      aria-labelledby={`${id}-titulo`}
      aria-describedby={`${id}-texto`}
    >
      <div className="consent-cuerpo">
        <span className="consent-icono" aria-hidden="true">
          <ShieldCheck size={22} strokeWidth={1.8} />
        </span>
        <div className="flex min-w-0 flex-col gap-1.5">
          <h2 id={`${id}-titulo`} className="consent-titulo">
            ¿Nos ayudas a mejorar las recomendaciones?
          </h2>
          <p id={`${id}-texto`} className="consent-texto">
            Con tu permiso guardamos <strong>de forma anónima</strong> tus gustos, el mes de viaje y
            los lugares que eliges para entrenar nuestros modelos. No pedimos nombre, correo ni
            ubicación exacta.
          </p>
        </div>
      </div>

      <OpcionesConsentimiento
        mejorarModelo={mejorarModelo}
        onMejorarModeloChange={setMejorarModelo}
      />

      <div className="consent-pie">
        <Link to="/privacidad" className="consent-enlace">
          Aviso de privacidad
        </Link>
        <div className="consent-botones">
          <Button variant="secondary" onClick={() => decidir(false)}>
            Solo lo necesario
          </Button>
          <Button onClick={() => decidir(true)}>Aceptar y ayudar</Button>
        </div>
      </div>
    </section>
  )
}
