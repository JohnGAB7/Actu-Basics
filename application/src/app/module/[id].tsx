import { router, useLocalSearchParams } from 'expo-router';
import { Linking } from 'react-native';
import { SessionRow, SheetRow, VideoRow } from '../../components/parts';
import { Card, Head, Icon, Row, Screen, T } from '../../components/ui';
import { isDone, isOut, Module as M, moduleAt, useCatalogue } from '../../lib/content';
import { useT } from '../../lib/i18n';
import { useStore } from '../../lib/store';

/** Videos, sheets and files of a module: also shown under a session that is alone in its module. */
export function Around({ m, videos }: { m: M; videos?: string[] }) {
  const t = useT(), lang = useStore((s) => s.lang), v = m.videos.filter((x) => x.langue === lang && isOut(x) && !videos?.includes(x.id));
  return (
    <>
      {v.length ? <T look="label">{t('Vidéos', 'Videos')}</T> : null}{v.map((x) => <VideoRow key={x.id} v={x} />)}
      {m.fiches.length ? <T look="label" style={{ marginTop: 6 }}>{t(m.fiches.length > 1 ? 'Fiches résumé' : 'Fiche résumé', m.fiches.length > 1 ? 'Summary sheets' : 'Summary sheet')}</T> : null}{m.fiches.map((x) => <SheetRow key={x} id={x} />)}
      {m.fichiers.map((f) => <Card key={f.lien.fr} onPress={() => Linking.openURL(f.lien[lang]).catch(() => {})}><Row gap={14}><Icon name="download" /><T look="strong" color="ink" style={{ flex: 1 }}>{f.titre[lang]}</T></Row></Card>)}
    </>
  );
}
export default function ModuleScreen() {
  const { id, path } = useLocalSearchParams<{ id: string; path: string }>(), t = useT(), s = useStore((x) => x); useCatalogue();
  const at = moduleAt(path, id);
  if (!at) return <Screen><Head onBack={() => router.back()} /><T>{t('Ce module n’existe pas.', 'This module does not exist.')}</T></Screen>;
  const m = at.module, now = m.seances.find((x) => !isDone(s, x))?.id;
  return (
    <Screen>
      <Head title={`${at.path.titre[s.lang]} · ${m.code}`} onBack={() => router.back()} /><T look="big">{m.titre[s.lang]}</T>
      {m.seances.map((x) => <SessionRow key={x.id} x={x} now={x.id === now} />)}
      <Around m={m} />
    </Screen>
  );
}
