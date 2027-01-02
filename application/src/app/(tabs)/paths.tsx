import { router } from 'expo-router';
import { useMemo, useState } from 'react';
import { TextInput, View } from 'react-native';
import { PATH_ICON, SessionRow, SheetRow } from '../../components/parts';
import { Bar, Card, Icon, Row, Screen, T } from '../../components/ui';
import { isDone, isOut, sessionsOf, useCatalogue } from '../../lib/content';
import { useT } from '../../lib/i18n';
import { useStore } from '../../lib/store';
import { SANS, useTheme } from '../../lib/theme';

const flat = (s: string) => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/’/g, "'").toLowerCase();
export default function Paths() {
  const t = useT(), c = useTheme(), s = useStore((x) => x), cat = useCatalogue(), [q, setQ] = useState(''), ask = flat(q.trim());
  const found = useMemo(() => {
    if (ask.length < 2) return null;
    const ok = (...x: string[]) => flat(x.join(' ')).includes(ask);
    return { sessions: cat.parcours.flatMap((p) => p.domaines.flatMap((d) => d.modules.flatMap((m) => m.seances.filter((x) => ok(x.titre[s.lang], m.titre[s.lang]))))), sheets: Object.entries(cat.fiches).filter(([, f]) => ok(f.titre[s.lang])).map(([id]) => id) };
  }, [ask, cat, s.lang]);
  return (
    <Screen>
      <T look="big">{t('Parcours', 'Paths')}</T>
      <Row style={{ backgroundColor: c.card, borderRadius: 16, borderWidth: 1, borderColor: c.line, paddingHorizontal: 14 }}><Icon name="search" color={c.muted} /><TextInput value={q} onChangeText={setQ} placeholder={t('Chercher une notion', 'Search a topic')} placeholderTextColor={c.muted} accessibilityLabel={t('Chercher', 'Search')} style={{ flex: 1, minWidth: 0, height: 50, fontFamily: SANS, fontSize: 16, color: c.ink }} /></Row>
      {found ? <>
        {!found.sessions.length && !found.sheets.length ? <T>{t('Rien trouvé. Essaie un autre mot.', 'Nothing found. Try another word.')}</T> : null}
        {found.sessions.slice(0, 30).map((x) => <SessionRow key={x.id} x={x} />)}
        {found.sheets.slice(0, 30).map((id) => <SheetRow key={id} id={id} />)}
      </> : cat.parcours.map((p) => {
        const all = sessionsOf(p), done = all.filter((x) => isDone(s, x)).length, videos = p.domaines.flatMap((d) => d.modules).flatMap((m) => m.videos).filter((v) => v.langue === s.lang && isOut(v)).length, sheets = Object.values(cat.fiches).filter((f) => f.lab === p.id).length;
        const many = (n: number, fr: string, en: string) => (n ? `${n} ${t(fr, en)}${n > 1 ? 's' : ''}` : '');
        return (
          <Card key={p.id} onPress={() => router.push({ pathname: '/path/[id]', params: { id: p.id } })}>
            <Row gap={16}>
              <View style={{ width: 52, height: 52, borderRadius: 16, backgroundColor: c.blueSoft, alignItems: 'center', justifyContent: 'center' }}><Icon name={PATH_ICON[p.id]} size={25} color={c.blue} /></View>
              <View style={{ flex: 1 }}><T look="head">{p.titre[s.lang]}</T><T look="small">{[many(all.length, 'séance', 'session'), many(sheets, 'fiche', 'sheet'), many(videos, 'vidéo', 'video')].filter(Boolean).join(' · ')}</T></View>
              <Icon name="chevron-right" color={c.muted} />
            </Row>
            <Row style={{ marginTop: 6 }}><Bar value={done / all.length} /><T look="label">{`${done} / ${all.length}`}</T></Row>
          </Card>);
      })}
    </Screen>
  );
}
