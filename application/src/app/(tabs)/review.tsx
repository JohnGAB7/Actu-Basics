import { router } from 'expo-router';
import { View } from 'react-native';
import { Button, Card, Icon, Ring, Row, Screen, T } from '../../components/ui';
import { useT } from '../../lib/i18n';
import { counts } from '../../lib/review';
import { useStore } from '../../lib/store';
import { useTheme } from '../../lib/theme';

export default function Review() {
  const t = useT(), c = useTheme(), s = useStore((x) => x), n = counts(s);
  return (
    <Screen>
      <T look="big">{t('Réviser', 'Review')}</T>
      <Card style={{ gap: 14 }}>
        <Row gap={16}><Ring value={n.total ? n.known / n.total : 0} color={c.good}><Icon name="layers" color={c.blue} /></Ring><View style={{ flex: 1, gap: 2 }}><T look="head">{t('Les termes, en deux langues', 'The terms, in two languages')}</T><T look="small">{n.total ? t(`${n.known} bien connus sur ${n.total}`, `${n.known} well known out of ${n.total}`) : t('Ils arrivent dès ta première séance.', 'They arrive with your first session.')}</T></View></Row>
        <Button title={n.today ? t(`Revoir ${n.today} ${n.today > 1 ? 'termes' : 'terme'}`, `Review ${n.today} ${n.today > 1 ? 'terms' : 'term'}`) : t('Rien à revoir aujourd’hui', 'Nothing to review today')} disabled={!n.today} onPress={() => router.push('/cards')} />
      </Card>
      <Card style={{ gap: 14 }}>
        <Row gap={16}><View style={{ width: 74, height: 74, borderRadius: 37, backgroundColor: n.errors ? c.badSoft : c.goodSoft, alignItems: 'center', justifyContent: 'center' }}><T look="title" color={n.errors ? 'bad' : 'good'}>{n.errors}</T></View><View style={{ flex: 1, gap: 2 }}><T look="head">{t('Les questions manquées', 'The missed questions')}</T><T look="small">{t('Chacune disparaît quand tu y réponds juste.', 'Each one goes away once you get it right.')}</T></View></Row>
        <Button kind="line" title={n.errors ? t('Les reprendre', 'Take them again') : t('Aucune pour l’instant', 'None for now')} disabled={!n.errors} onPress={() => router.push('/errors')} />
      </Card>
      <T look="small">{t('Un terme su revient après 3, 7, 30, puis 90 jours. Un terme oublié revient le jour même.', 'A term you know returns after 3, 7, 30, then 90 days. A forgotten one returns the same day.')}</T>
    </Screen>
  );
}
