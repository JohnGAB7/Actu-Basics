import { router } from 'expo-router';
import { View } from 'react-native';
import { PATH_ICON, VideoRow } from '../../components/parts';
import { Bar, Card, Icon, Ring, Row, Screen, T } from '../../components/ui';
import { doneParts, isOut, needed, nextSession, placeOf, useCatalogue } from '../../lib/content';
import { useT } from '../../lib/i18n';
import { counts } from '../../lib/review';
import { day, streak, useStore } from '../../lib/store';
import { NIGHT, useTheme } from '../../lib/theme';

export default function Today() {
  const t = useT(), c = useTheme(), s = useStore((x) => x), cat = useCatalogue();
  const next = nextSession(s), path = cat.parcours.find((p) => p.id === s.path)!, place = next && placeOf(next.id);
  const today = s.days[day()] || 0, row = streak(s.days), cards = counts(s), hour = new Date().getHours(), week = Array.from({ length: 7 }, (_, i) => day(i - 6));
  const news = cat.parcours.flatMap((p) => p.domaines.flatMap((d) => d.modules.flatMap((m) => m.videos.map((v) => ({ v, p }))))).filter(({ v }) => v.langue === s.lang && isOut(v)).sort((a, b) => b.v.sortie.localeCompare(a.v.sortie))[0];
  const review = cards.today + cards.errors;
  return (
    <Screen>
      <T look="big">{hour < 18 && hour > 4 ? t('Bonjour', 'Hello') : t('Bonsoir', 'Good evening')}</T>
      <Card tone="main" onPress={() => (next ? router.push({ pathname: '/session/[id]', params: { id: next.id } }) : router.push('/paths'))} style={{ gap: 6 }}>
        <Row gap={8}><Icon name={PATH_ICON[path.id]} size={16} color={NIGHT.gold} /><T look="label" color={NIGHT.gold}>{next ? (doneParts(s, next) ? t('Continuer la séance', 'Continue the session') : t('Ta prochaine séance', 'Your next session')) : t('Parcours à jour', 'Path up to date')}</T></Row>
        <T look="title" color={NIGHT.text}>{next ? next.titre[s.lang] : t('Tu as terminé les séances de ce parcours.', 'You have finished the sessions of this path.')}</T>
        <T look="small" color={NIGHT.soft}>{next ? `${path.titre[s.lang]} · ${place!.module.code}` : t('Choisis un autre parcours pour continuer.', 'Choose another path to go on.')}</T>
        {next ? <Row style={{ marginTop: 8 }}><Bar value={doneParts(s, next) / needed(next).length} color={NIGHT.gold} track={NIGHT.box} /><Icon name="arrow-right" color={NIGHT.text} /></Row> : null}
      </Card>
      <Card>
        <Row gap={18}>
          <Ring value={today / s.goal} color={c.gold}><T look="strong">{`${today}/${s.goal}`}</T></Ring>
          <View style={{ flex: 1, gap: 4 }}>
            <T look="head">{today >= s.goal ? t('Objectif atteint', 'Goal reached') : t('Ton objectif du jour', 'Your goal today')}</T>
            <T look="small">{row > 1 ? t(`${row} jours de suite.`, `${row} days in a row.`) : today >= s.goal ? t('À demain pour la suite.', 'See you tomorrow for more.') : t('Quelques minutes suffisent.', 'A few minutes are enough.')}</T>
          </View>
        </Row>
        <Row style={{ justifyContent: 'space-between', marginTop: 8 }} gap={4}>{week.map((d) => <View key={d} style={{ alignItems: 'center', gap: 6 }}>
          <View style={{ width: 28, height: 28, borderRadius: 14, alignItems: 'center', justifyContent: 'center', backgroundColor: s.days[d] ? c.gold : c.soft }}>{s.days[d] ? <Icon name="check" size={15} color="#0B1B33" /> : null}</View>
          <T look="label" color={d === day() ? 'ink' : 'muted'}>{new Date(d + 'T12:00').toLocaleDateString(s.lang === 'fr' ? 'fr-FR' : 'en-GB', { weekday: 'narrow' })}</T></View>)}</Row>
      </Card>
      <Card onPress={() => router.push('/review')}>
        <Row gap={14}><Icon name="repeat" size={24} color={c.blue} /><View style={{ flex: 1 }}><T look="label">{t('Réviser', 'Review')}</T><T look="head">{review ? t(`${review} à revoir aujourd’hui`, `${review} to review today`) : t('Rien à revoir aujourd’hui', 'Nothing to review today')}</T></View><Icon name="chevron-right" color={c.muted} /></Row>
      </Card>
      {news ? <Card style={{ gap: 12 }}><T look="label">{t('La dernière vidéo', 'The latest video')}</T><VideoRow v={news.v} label={news.p.titre[s.lang]} /></Card> : null}
    </Screen>
  );
}
