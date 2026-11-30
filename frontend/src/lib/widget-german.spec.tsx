import { describe, it, expect } from "vitest"
import { createInstance } from "i18next"
import { I18nextProvider } from "react-i18next"
import { render, screen } from "@testing-library/react"
import de from "../locales/de/translation.json"
import en from "../locales/en/translation.json"
import { descriptorWidgetLabel } from "./descriptor-i18n"
import { TableWidgetRenderer } from "../components/widgets/widget-renderers/table-widget"

describe("German widgets with real i18next", () => {
  it("resolves colon keys, currency variants and preserves plugin labels", async () => {
    const i18n = createInstance()
    await i18n.init({ lng: "de", resources: { de: { translation: de } } })
    expect(descriptorWidgetLabel(i18n.t, "quote:sent-count", "Quotes sent")).toBe("Gesendete Angebote")
    expect(descriptorWidgetLabel(i18n.t, "invoice:count", "Total invoices")).toBe("Rechnungen insgesamt")
    expect(descriptorWidgetLabel(i18n.t, "invoice:pending-total:EUR", "Pending invoices total (EUR)")).toBe("Summe offener Rechnungen (EUR)")
    expect(descriptorWidgetLabel(i18n.t, "plugin:custom", "Custom label")).toBe("Custom label")
  })
  it("renders translated columns and status without changing row data, and switches language", async () => {
    const i18n = createInstance()
    await i18n.init({ lng: "de", resources: { de: { translation: de }, en: { translation: en } } })
    const widget = { id: "invoice:all", kind: "table", label: "Alle Rechnungen", columns: [{ key: "issueDate", label: "Issue date" }, { key: "status", label: "Status" }], rows: [{ issueDate: "2026-11-28", status: "draft" }] }
    const view = render(<I18nextProvider i18n={i18n}><TableWidgetRenderer widget={widget} /></I18nextProvider>)
    expect(screen.getByText("Ausstellungsdatum")).toBeTruthy()
    expect(screen.getByText("Entwurf")).toBeTruthy()
    expect(widget.rows[0].status).toBe("draft")
    await i18n.changeLanguage("en")
    view.rerender(<I18nextProvider i18n={i18n}><TableWidgetRenderer widget={widget} /></I18nextProvider>)
    expect(screen.getByText("Issue date")).toBeTruthy()
    expect(screen.getByText("Draft")).toBeTruthy()
  })
})
