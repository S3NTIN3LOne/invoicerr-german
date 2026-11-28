import assert from 'node:assert/strict'
import fs from 'node:fs'
import i18next from 'i18next'

const de = JSON.parse(fs.readFileSync(new URL('../src/locales/de/translation.json', import.meta.url), 'utf8'))
await i18next.init({ lng: 'de', fallbackLng: false, resources: { de: { translation: de } } })
for (const [key, one, other] of [
  ['clients.import.confirm', '1 Kunden importieren', '2 Kunden importieren'],
  ['clients.import.summary.duplicates', '1 Duplikat', '2 Duplikate'],
  ['settings.billing.seats', '1 Benutzerplatz', '2 Benutzerplätze'],
  ['settings.billing.daysRemaining', 'Noch 1 Tag', 'Noch 2 Tage'],
  ['documents.form.stepped.recap.lineCountValue', '1 Position', '2 Positionen'],
]) {
  assert.equal(i18next.t(key, { count: 1 }), one)
  assert.equal(i18next.t(key, { count: 2 }), other)
}
console.log('10 German singular/plural runtime assertions passed.')
