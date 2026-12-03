import { TIKTOK_URL } from '@/config/constants'

// Lucide ya no incluye íconos de marcas; este sigue su mismo estilo de trazo.
function IconoTiktok() {
  return (
    <svg
      width="20"
      height="20"
      viewBox="0 0 24 24"
      fill="none"
      stroke="currentColor"
      strokeWidth="1.8"
      strokeLinecap="round"
      strokeLinejoin="round"
      aria-hidden="true"
    >
      <path d="M10 11.5a4.25 4.25 0 1 0 4 4.25V3c.6 2.6 2.6 4.6 5 5" />
    </svg>
  )
}

export function Footer() {
  return (
    <footer className="wrap w-full pt-0">
      <div className="flex flex-col gap-4 rounded-[20px] bg-tinta px-5 py-5 text-ala sm:px-7">
        <div className="flex flex-col gap-4 sm:flex-row sm:items-center sm:justify-between">
          <p className="flex flex-col">
            <span className="font-display text-lg font-semibold text-cempasuchil">
              ¿Sabías que también estamos en redes?
            </span>
            <span className="text-sm">Síguenos y descubre más rincones de Michoacán.</span>
          </p>
          <a
            href={TIKTOK_URL}
            target="_blank"
            rel="noopener noreferrer"
            aria-label="TikTok (se abre en otra pestaña)"
            className="grid size-11 place-items-center rounded-control bg-white text-tinta shadow-suave transition-colors hover:bg-naranja-boton hover:text-white"
          >
            <IconoTiktok />
          </a>
        </div>
        <p className="border-t border-ala/15 pt-4 text-xs">
          Proyecto prototípico de estudiantes de 5to semestre de la carrera de Licenciatura en
          Ciencia de Datos para Negocios. No es un sitio oficial.
        </p>
      </div>
    </footer>
  )
}
