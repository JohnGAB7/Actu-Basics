import { router, useLocalSearchParams } from 'expo-router';
import { Pressable, View } from 'react-native';
import { PATH_ICON, SheetRow } from '../../components/parts';
import { Button, Card, Head, Icon, Ring, Row, Screen, T } from '../../components/ui';
import { doneParts, hasContent, isDone, isOut, needed, useCatalogue } from '../../lib/content';
import { useT } from '../../lib/i18n';
import { set, useStore } from '../../lib/store';
import { NIGHT, useTheme } from '../../lib/theme';

export default function PathScreen() {
  const { id } = useLocalSearchParams<{ id: string }>(), t = useT(), c = useTheme(), s = useStore((x) => x), cat = useCatalogue(), p = cat.parcours.find((x) => x.id === id);
  if (!p) return <Screen><Head onBack={() => router.back()} /><T>{t('Ce parcours n’existe pas.', 'This path does not exist.')}</T></Screen>;
  const placed = new Set(p.domaines.flatMap((d) => d.modules.flatMap((m) => m.fiches))), others = Object.entries(cat.fiches).filter(([k, f]) => f.lab === p.id && !placed.has(k)).map(([k]) => k);
  return (
    <Screen>
      <Head onBack={() => router.back()} />
      <Card tone="main" style={{ gap: 6 }}><Icon name={PATH_ICON[p.id]} size={28} color={NIGHT.gold} /><T look="big" color={NIGHT.text}>{p.titre[s.lang]}</T><T color={NIGHT.soft}>{p.sous[s.lang]}</T></Card>
      {s.path === p.id ? null : <Button kind="line" icon="star" title={t('Suivre ce parcours', 'Follow this path')} onPress={() => set({ path: p.id, last: null })} />}
      {p.domaines.map((d) => {
        const open = d.modules.filter(hasContent), later = d.modules.filter((m) => !hasContent(m));
        return (
          <View key={d.id} style={{ gap: 10, marginTop: 10 }}>
            <T look="title">{d.titre[s.lang]}</T>{d.accroche[s.lang] ? <T look="small">{d.accroche[s.lang]}</T> : null}
            {open.map((m) => {
              const n = m.seances.length, done = n > 0 && m.seances.every((x) => isDone(s, x)), part = n ? m.seances.reduce((a, x) => a + doneParts(s, x) / needed(x).length, 0) / n : 0;
              const what = [n ? t(n > 1 ? `${n} séances` : 'Séance', n > 1 ? `${n} sessions` : 'Session') : '', m.videos.some((v) => v.langue === s.lang && isOut(v)) ? t('vidéo', 'video') : '', m.fiches.length ? t(m.fiches.length > 1 ? `${m.fiches.length} fiches` : 'fiche', m.fiches.length > 1 ? `${m.fiches.length} sheets` : 'sheet') : ''].filter(Boolean).join(' · ');
              return (
                <Pressable key={m.id} accessibilityRole="button" accessibilityLabel={`${m.code}. ${m.titre[s.lang]}`} onPress={() => (n === 1 ? router.push({ pathname: '/session/[id]', params: { id: m.seances[0].id } }) : router.push({ pathname: '/module/[id]', params: { id: m.id, path: p.id } }))} style={({ pressed }) => ({ flexDirection: 'row', gap: 14, alignItems: 'center', paddingVertical: 8, opacity: pressed ? 0.6 : 1 })}>
                  <Ring size={50} value={part} color={done ? c.good : c.gold}>{done ? <Icon name="check" size={18} color={c.good} /> : <T look="label" color="ink">{m.code.replace(/^[A-Z]+0*(?=\d)/, '')}</T>}</Ring>
                  <View style={{ flex: 1 }}><T look="strong" color="ink">{m.titre[s.lang]}</T><T look="small">{what.charAt(0).toUpperCase() + what.slice(1)}</T></View><Icon name="chevron-right" color={c.muted} />
                </Pressable>);
            })}
            {later.length ? <View style={{ borderLeftWidth: 2, borderColor: c.line, paddingLeft: 14, gap: 6 }}><T look="label">{t('À venir', 'Coming later')}</T>{later.map((m) => <T key={m.id} look="small">{m.titre[s.lang]}</T>)}</View> : null}
          </View>);
      })}
      {others.length ? <View style={{ gap: 10, marginTop: 10 }}><T look="title">{t('Autres fiches résumé', 'More summary sheets')}</T>{others.map((k) => <SheetRow key={k} id={k} />)}</View> : null}
    </Screen>
  );
}
