import { router, useLocalSearchParams } from 'expo-router';
import { useState } from 'react';
import { Linking, Platform, View } from 'react-native';
import { Any, Inset, Rich, Table, WithFormulas } from '../../components/Rich';
import { Button, Card, Head, Screen, T } from '../../components/ui';
import { sheet, useCatalogue } from '../../lib/content';
import { useT } from '../../lib/i18n';
import { sharePdf } from '../../lib/pdf';
import { useStore } from '../../lib/store';
import { NIGHT, useTheme } from '../../lib/theme';

export default function SheetScreen() {
  const { id } = useLocalSearchParams<{ id: string }>(), t = useT(), c = useTheme(), lang = useStore((s) => s.lang), f = useCatalogue().fiches[id], x = sheet(lang, id), [busy, setBusy] = useState(false), [failed, setFailed] = useState(false);
  if (!f || !x) return <Screen><Head onBack={() => router.back()} /><T>{t('Cette fiche n’existe pas.', 'This sheet does not exist.')}</T></Screen>;
  const pdf = async () => {
    if (Platform.OS === 'web') { Linking.openURL(f.pdf[lang]); return; }
    setBusy(true); setFailed(false); await sharePdf(f.pdf[lang], f.titre[lang]).catch(() => setFailed(true)); setBusy(false);
  };
  return (
    <WithFormulas list={x.F}>
      <Screen>
        <Head title={f.etiquette[lang]} onBack={() => router.back()} />
        <Card tone="main"><T look="label" color={NIGHT.gold}>{t('Fiche résumé', 'Summary sheet')}</T><T look="title" color={NIGHT.text}>{f.titre[lang]}</T></Card>
        {x.blocs.map((b, i) => (b.h !== undefined ? <View key={i} style={{ marginTop: 12, borderLeftWidth: 4, borderColor: c.gold, paddingLeft: 12 }}><Inset by={16}><Rich x={b.h} look="question" /></Inset></View>
          : b.t ? <Table key={i} head={b.t[0]} rows={b.t.slice(1)} />
          : b.l !== undefined ? <View key={i} style={{ flexDirection: 'row', gap: 10, marginLeft: b.in ? 20 : 0 }}><T color="blue" look="strong" style={{ width: 22, textAlign: 'center' }}>{b.l || '•'}</T><Inset by={32 + (b.in ? 20 : 0)}><Rich x={b.p as never} style={{ flex: 1 }} /></Inset></View>
          : <Any key={i} x={b.p!} />))}
        <Button style={{ marginTop: 12 }} icon="share-2" busy={busy} title={t('Enregistrer ou partager le PDF', 'Save or share the PDF')} onPress={pdf} />
        {failed ? <T look="small" color="bad">{t('Le PDF demande une connexion la première fois. Réessaie.', 'The PDF needs a connection the first time. Try again.')}</T> : <T look="small" center>{t('La fiche reste lisible ici sans connexion.', 'The sheet stays readable here without a connection.')}</T>}
      </Screen>
    </WithFormulas>
  );
}
