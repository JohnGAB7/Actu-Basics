import { getLocales } from 'expo-localization';
import { useEffect, useState } from 'react';
import { Image, View } from 'react-native';
import { PATH_ICON } from '../components/parts';
import { Button, Card, Icon, Pill, Row, Screen, T } from '../components/ui';
import { useCatalogue } from '../lib/content';
import { useT } from '../lib/i18n';
import { setReminder } from '../lib/reminders';
import { set, useStore } from '../lib/store';
import { useTheme } from '../lib/theme';

export const TIMES = ['07:30', '12:30', '18:00', '19:00', '21:00'];
const LOGO = { fr: [require('../../assets/logo-light.png'), require('../../assets/logo-dark.png')], en: [require('../../assets/logo-light-en.png'), require('../../assets/logo-dark-en.png')] };
export function Logo({ size }: { size: number }) {
  const c = useTheme(), lang = useStore((s) => s.lang);
  return <Image source={LOGO[lang][c.dark ? 1 : 0]} style={{ width: size, height: size, alignSelf: 'center' }} accessibilityLabel="Actu-Basics" />;
}
export default function Welcome() {
  const t = useT(), c = useTheme(), { lang, path, goal } = useStore((s) => s), paths = useCatalogue().parcours, [page, setPage] = useState(0), [time, setTime] = useState<string | null>(null);
  useEffect(() => { set({ lang: getLocales()[0]?.languageCode === 'fr' ? 'fr' : 'en' }); }, []);
  const end = async () => { if (time) await setReminder(time).catch(() => false); set({ ready: true }); };
  return (
    <Screen footer={<Button title={page < 2 ? t('Continuer', 'Continue') : t('Commencer', 'Start')} onPress={() => (page < 2 ? setPage(page + 1) : end())} />}>
      <Row gap={6} style={{ marginBottom: 12 }}>{[0, 1, 2].map((i) => <View key={i} style={{ height: 5, flex: 1, borderRadius: 3, backgroundColor: i <= page ? c.gold : c.soft }} />)}</Row>
      {page === 0 ? <>
        <Logo size={190} />
        <T look="big" center>{t('Bienvenue', 'Welcome')}</T>
        <T center>{t('Statistique, probabilités, mathématiques, actuariat et Excel : des séances courtes, des vidéos et des exercices corrigés pas à pas.', 'Statistics, probability, mathematics, actuarial science and Excel: short sessions, videos and exercises solved step by step.')}</T>
        <T look="label" style={{ marginTop: 12 }}>{t('Ma langue', 'My language')}</T>
        <Row><Pill title="Français" on={lang === 'fr'} onPress={() => set({ lang: 'fr' })} /><Pill title="English" on={lang === 'en'} onPress={() => set({ lang: 'en' })} /></Row>
      </> : page === 1 ? <>
        <T look="big">{t('Par où commencer ?', 'Where do you start?')}</T><T>{t('Tous les parcours restent ouverts. Tu pourras changer à tout moment.', 'Every path stays open. You can change at any time.')}</T>
        {paths.map((p) => <Card key={p.id} onPress={() => set({ path: p.id, last: null })} style={{ borderColor: p.id === path ? c.gold : c.line, borderWidth: 2, backgroundColor: p.id === path ? c.goldSoft : c.card }}><Row gap={14}><Icon name={PATH_ICON[p.id]} color={p.id === path ? c.goldInk : c.blue} size={24} /><View style={{ flex: 1 }}><T look="strong" color="ink">{p.titre[lang]}</T><T look="small">{p.sous[lang]}</T></View></Row></Card>)}
      </> : <>
        <T look="big">{t('Ton rythme', 'Your pace')}</T><T>{t('Une activité dure de cinq à dix minutes : une partie de séance ou une révision.', 'An activity takes five to ten minutes: part of a session or a review.')}</T>
        <T look="label">{t('Activités par jour', 'Activities a day')}</T>
        <Row>{[1, 2, 3, 4].map((n) => <Pill key={n} title={String(n)} on={goal === n} onPress={() => set({ goal: n })} />)}</Row>
        <T look="label" style={{ marginTop: 12 }}>{t('Un rappel, si tu veux', 'A reminder, if you like')}</T>
        <Row style={{ flexWrap: 'wrap' }} gap={8}><Pill title={t('Sans rappel', 'No reminder')} on={!time} onPress={() => setTime(null)} />{TIMES.map((x) => <Pill key={x} title={x} on={time === x} onPress={() => setTime(x)} />)}</Row>
      </>}
    </Screen>
  );
}
