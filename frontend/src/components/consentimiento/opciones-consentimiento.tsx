import { useId } from 'react'

interface OpcionesConsentimientoProps {
  mejorarModelo: boolean
  onMejorarModeloChange: (mejorarModelo: boolean) => void
}

/** Las dos categorías de datos: las necesarias, fijas, y la de mejorar el modelo, opcional. */
export function OpcionesConsentimiento({
  mejorarModelo,
  onMejorarModeloChange,
}: OpcionesConsentimientoProps) {
  const id = useId()

  return (
    <dl className="consent-opciones">
      <div className="consent-opcion">
        <dt>
          <strong>Necesarios</strong> · hacen funcionar tu ruta
        </dt>
        <dd className="consent-siempre">Siempre activos</dd>
      </div>
      <div className="consent-opcion">
        <dt id={`${id}-mejorar`}>
          <strong>Mejorar el modelo</strong> · tus respuestas, sin datos personales
        </dt>
        <dd>
          <button
            type="button"
            role="switch"
            className="consent-switch"
            aria-checked={mejorarModelo}
            aria-labelledby={`${id}-mejorar`}
            onClick={() => onMejorarModeloChange(!mejorarModelo)}
          >
            <span className="switch-track" aria-hidden="true">
              <span className="switch-thumb" />
            </span>
          </button>
        </dd>
      </div>
    </dl>
  )
}
