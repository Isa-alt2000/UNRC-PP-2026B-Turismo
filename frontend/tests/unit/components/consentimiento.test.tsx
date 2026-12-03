import { screen } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { ConsentimientoBanner } from '@/components/consentimiento'
import { PrivacidadPage } from '@/pages/privacidad-page'
import { useConsentimientoStore } from '@/stores'
import { renderApp } from '../test-utils'

beforeEach(() => {
  useConsentimientoStore.setState({ mejorarModelo: null })
})

const banner = () =>
  screen.queryByRole('dialog', { name: '¿Nos ayudas a mejorar las recomendaciones?' })

describe('ConsentimientoBanner', () => {
  it('aparece mientras no hay elección, con la opción de ayudar apagada', () => {
    renderApp(<ConsentimientoBanner />)

    expect(banner()).toBeInTheDocument()
    expect(screen.getByRole('switch', { name: /Mejorar el modelo/ })).not.toBeChecked()
    expect(screen.getByRole('link', { name: 'Aviso de privacidad' })).toHaveAttribute(
      'href',
      '/privacidad'
    )
  })

  it('no aparece si ya se eligió', () => {
    useConsentimientoStore.setState({ mejorarModelo: false })
    renderApp(<ConsentimientoBanner />)

    expect(banner()).not.toBeInTheDocument()
  })

  it('"Aceptar y ayudar" guarda el permiso y cierra el banner', async () => {
    renderApp(<ConsentimientoBanner />)

    await userEvent.click(screen.getByRole('button', { name: 'Aceptar y ayudar' }))

    expect(useConsentimientoStore.getState().mejorarModelo).toBe(true)
    expect(banner()).not.toBeInTheDocument()
  })

  it('"Solo lo necesario" guarda que no y cierra el banner', async () => {
    renderApp(<ConsentimientoBanner />)

    await userEvent.click(screen.getByRole('button', { name: 'Solo lo necesario' }))

    expect(useConsentimientoStore.getState().mejorarModelo).toBe(false)
    expect(banner()).not.toBeInTheDocument()
  })

  it('mover el interruptor no decide por sí solo', async () => {
    renderApp(<ConsentimientoBanner />)
    const interruptor = screen.getByRole('switch', { name: /Mejorar el modelo/ })

    await userEvent.click(interruptor)

    expect(interruptor).toBeChecked()
    expect(useConsentimientoStore.getState().mejorarModelo).toBeNull()
  })
})

describe('PrivacidadPage', () => {
  it('permite retirar el permiso en cualquier momento', async () => {
    useConsentimientoStore.setState({ mejorarModelo: true })
    renderApp(<PrivacidadPage />, { route: '/privacidad' })
    const interruptor = screen.getByRole('switch', { name: /Mejorar el modelo/ })
    expect(interruptor).toBeChecked()

    await userEvent.click(interruptor)

    expect(interruptor).not.toBeChecked()
    expect(useConsentimientoStore.getState().mejorarModelo).toBe(false)
  })
})
