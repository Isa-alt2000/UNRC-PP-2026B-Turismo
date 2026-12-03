import { ChevronLeft } from 'lucide-react'
import { useLocation, useNavigate } from 'react-router'
import { OpcionesConsentimiento } from '@/components/consentimiento'
import { Screen } from '@/components/layouts'
import { Button } from '@/components/ui'
import { NAVEGACION_ATRAS } from '@/config/constants'
import { useFocusOnMount } from '@/hooks/use-focus-on-mount'
import { useConsentimientoStore } from '@/stores'

/** Qué datos se guardarían y dónde cambiar la elección del banner en cualquier momento. */
export function PrivacidadPage() {
  const titulo = useFocusOnMount<HTMLHeadingElement>()
  const navigate = useNavigate()
  const { key } = useLocation()
  const mejorarModelo = useConsentimientoStore((s) => s.mejorarModelo)
  const decidir = useConsentimientoStore((s) => s.decidir)

  // Si se abrió directo, no hay pantalla anterior a la cual volver.
  const volver = () => void (key === 'default' ? navigate('/', NAVEGACION_ATRAS) : navigate(-1))

  return (
    <Screen conCintillo>
      <div className="wrap">
        <article className="mx-auto flex max-w-[40rem] flex-col gap-6">
          <Button variant="secondary" size="small" className="self-start" onClick={volver}>
            <ChevronLeft size={18} strokeWidth={1.8} aria-hidden="true" />
            Volver
          </Button>

          <h1 className="h1" tabIndex={-1} ref={titulo}>
            Aviso de privacidad
          </h1>

          <section className="flex flex-col gap-2">
            <h2 className="h2">Qué guardaríamos</h2>
            <p className="lead-sm">
              Solo si nos das permiso, guardaríamos de forma anónima tus gustos, el mes de viaje, tu
              punto de partida y los lugares que eliges. Con eso entrenaríamos de nuevo los modelos
              que ordenan las recomendaciones.
            </p>
          </section>

          <section className="flex flex-col gap-2">
            <h2 className="h2">Qué nunca pedimos</h2>
            <p className="lead-sm">
              No pedimos nombre, correo, teléfono ni ubicación exacta, y no usamos cookies de
              publicidad.
            </p>
          </section>

          <section className="flex flex-col gap-2">
            <h2 className="h2">Estado actual</h2>
            <p className="lead-sm">
              Por ahora no enviamos ni guardamos tus respuestas en ningún servidor. Tu elección se
              recuerda solo en este navegador para no volver a preguntarte.
            </p>
          </section>

          <section className="flex flex-col gap-3">
            <h2 className="h2">Tu elección</h2>
            <p className="lead-sm">Puedes cambiarla cuando quieras; se guarda al momento.</p>
            <OpcionesConsentimiento
              mejorarModelo={mejorarModelo ?? false}
              onMejorarModeloChange={decidir}
            />
          </section>

          <p className="source">
            Proyecto prototípico de estudiantes de 5to semestre de la carrera de Licenciatura en
            Ciencia de Datos para Negocios. No es un sitio oficial.
          </p>
        </article>
      </div>
    </Screen>
  )
}
