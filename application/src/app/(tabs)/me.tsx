import { router } from 'expo-router';
import { useState } from 'react';
import { Linking, View } from 'react-native';
import { PATH_ICON } from '../../components/parts';
import { Bar, Card, Icon, IconName, Pill, Row, Screen, T } from '../../components/ui';
import { isDone, sessionsOf, useCatalogue } from '../../lib/content';
import { useT } from '../../lib/i18n';
import { setReminder } from '../../lib/reminders';
import { counts } from '../../lib/review';
import { set, streak, useStore } from '../../lib/store';
import { useTheme } from '../../lib/theme';
import { Logo, TIMES } from '../welcome';

export default function Me() {
  const t = useT(), c = useTheme(), s = useStore((x) => x), cat = useCatalogue(), [refused, setRefused] = useState(false);
  const done = cat.parcours.flatMap(sessionsOf).filter((x) => isDone(s, x)).length, row = streak(s.days), known = counts(s).known;
  const numbers: [number, string][] = [[done, t(done > 1 ? 'séances terminées' : 'séance terminée', done === 1 ? 'session finished' : 'sessions finished')], [Object.values(s.days).reduce((a, b) => a + b, 0), t('activités', 'activities')], [known, t(known > 1 ? 'termes bien connus' : 'terme bien connu', known === 1 ? 'term well known' : 'terms well known')], [row, t(row > 1 ? 'jours de suite' : 'jour de suite', row === 1 ? 'day in a row' : 'days in a row')]];
  const choose = async (time: string | null) => setRefused(!(await setReminder(time).catch(() => false)));
  const link = (icon: IconName, title: string, go: () => void) => <Card onPress={go} key={title}><Row><Icon name={icon} /><T look="strong" color="ink" style={{ flex: 1 }}>{title}</T><Icon name="chevron-right" color={c.muted} /></Row></Card>;
  const block = (title: string, pills: { k: string; title: string; on: boolean; go: () => void }[]) => <View style={{ gap: 10 }}><T look="label">{title}</T><Row style={{ flexWrap: 'wrap' }} gap={8}>{pills.map((p) => <Pill key={p.k} title={p.title} on={p.on} onPress={p.go} />)}</Row></View>;
  return (
    <Screen>
      <T look="big">{t('Ma progression', 'My progress')}</T>
      <Row gap={10} style={{ flexWrap: 'wrap' }}>{numbers.map(([n, l]) => <Card key={l} style={{ flexGrow: 1, flexBasis: '44%', gap: 0 }}><T look="big">{n}</T><T look="small">{l}</T></Card>)}</Row>
      <Card style={{ gap: 14 }}>{cat.parcours.map((p) => { const all = sessionsOf(p), n = all.filter((x) => isDone(s, x)).length; return <Row key={p.id}><Icon name={PATH_ICON[p.id]} color={c.blue} /><View style={{ flex: 1, gap: 6 }}><T look="label" color="ink">{p.titre[s.lang]}</T><View style={{ flexDirection: 'row' }}><Bar value={n / all.length} /></View></View><T look="label" style={{ width: 52, textAlign: 'right' }}>{`${n} / ${all.length}`}</T></Row>; })}</Card>
      <T look="title" style={{ marginTop: 10 }}>{t('Réglages', 'Settings')}</T>
      {block(t('Langue', 'Language'), [{ k: 'fr', title: 'Français', on: s.lang === 'fr', go: () => set({ lang: 'fr' }) }, { k: 'en', title: 'English', on: s.lang === 'en', go: () => set({ lang: 'en' }) }])}
      {block(t('Activités par jour', 'Activities a day'), [1, 2, 3, 4].map((n) => ({ k: String(n), title: String(n), on: s.goal === n, go: () => set({ goal: n }) })))}
      {block(t('Rappel quotidien', 'Daily reminder'), [{ k: 'no', title: t('Aucun', 'None'), on: !s.reminder, go: () => choose(null) }, ...TIMES.map((x) => ({ k: x, title: x, on: s.reminder === x, go: () => choose(x) }))])}
      {refused ? <T look="small" color="bad">{t('Les notifications sont bloquées. Autorise-les dans les réglages du téléphone.', 'Notifications are blocked. Allow them in the phone settings.')}</T> : null}
      {block(t('Apparence', 'Appearance'), ([['auto', t('Comme le téléphone', 'Like the phone')], ['light', t('Clair', 'Light')], ['dark', t('Sombre', 'Dark')]] as const).map(([k, title]) => ({ k, title, on: s.theme === k, go: () => set({ theme: k }) })))}
      <View style={{ gap: 10, marginTop: 6 }}>
        {link('user', t('Mon compte', 'My account'), () => router.push('/account'))}
        {link('youtube', t('La chaîne YouTube', 'The YouTube channel'), () => { Linking.openURL(`https://www.youtube.com/@${cat.chaines[s.lang]}`).catch(() => {}); })}
        {link('shield', t('Confidentialité', 'Privacy'), () => router.push('/privacy'))}
      </View>
      <View style={{ marginTop: 16, gap: 6 }}><Logo size={110} /><T look="small" center>{t('Actu-Basics Assurance, citée dans les exemples, est une entreprise fictive.', 'Actu-Basics Insurance, named in the examples, is a fictional company.')}</T></View>
    </Screen>
  );
}
