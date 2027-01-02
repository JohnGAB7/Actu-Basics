import { router } from 'expo-router';
import { useState } from 'react';
import { Pressable, View } from 'react-native';
import { useSafeAreaInsets } from 'react-native-safe-area-context';
import { Bar, Button, Icon, IconButton, Ring, Row, T } from '../components/ui';
import { bad, good, tick } from '../lib/feel';
import { useT } from '../lib/i18n';
import { Card, deck, mark } from '../lib/review';
import { countActivity, get } from '../lib/store';
import { useTheme } from '../lib/theme';

export default function Cards() {
  const t = useT(), c = useTheme(), inset = useSafeAreaInsets(), [queue, setQueue] = useState<Card[]>(() => deck(get().lang)), [all] = useState(queue.length), [known, setKnown] = useState(0), [missed] = useState(() => new Set<string>()), [turned, setTurned] = useState(false), card = queue[0];
  const answer = (ok: boolean) => {
    (ok ? good : bad)(); setTurned(false);
    if (!missed.has(card.key)) mark(card.key, ok);                  // the first answer counts; a missed card comes back before the end
    if (ok && !missed.has(card.key)) setKnown(known + 1); if (!ok) missed.add(card.key);
    const rest = ok ? queue.slice(1) : [...queue.slice(1), card];
    if (!rest.length) countActivity();
    setQueue(rest);
  };
  const foot = { padding: 20, paddingTop: 0, paddingBottom: inset.bottom + 14 };
  return (
    <View style={{ flex: 1, backgroundColor: c.bg }}>
      <Row style={{ paddingTop: inset.top + 8, paddingHorizontal: 12, paddingBottom: 8 }}><IconButton name="x" label={t('Fermer', 'Close')} onPress={() => router.back()} /><Bar value={all ? 1 - queue.length / all : 1} color={c.blueFill} /><View style={{ width: 16 }} /></Row>
      {!card ? <>
        <View style={{ flex: 1, alignItems: 'center', justifyContent: 'center', gap: 16, padding: 28 }}><Ring size={150} value={all ? known / all : 1} color={c.good}>{all ? <T look="big">{`${known}/${all}`}</T> : <Icon name="check" size={52} color={c.good} />}</Ring><T look="big" center>{all ? t('Révision terminée', 'Review finished') : t('Rien à revoir', 'Nothing to review')}</T></View>
        <View style={foot}><Button title={t('Fermer', 'Close')} onPress={() => router.back()} /></View>
      </> : <>
        <View style={{ flex: 1, padding: 20, width: '100%', maxWidth: 560, alignSelf: 'center' }}>
          <Pressable accessibilityRole="button" accessibilityLabel={turned ? undefined : `${card.front}. ${t('Retourner la carte', 'Turn the card')}`} onPress={() => { tick(); setTurned(true); }} disabled={turned} style={{ flex: 1, borderRadius: 28, backgroundColor: c.card, borderWidth: 1, borderColor: c.line, padding: 26, alignItems: 'center', justifyContent: 'center', gap: 18 }}>
            <T look="big" center>{card.front}</T>
            {turned ? <><View style={{ width: 50, height: 3, borderRadius: 2, backgroundColor: c.gold }} /><T look="title" center color="blue">{card.back}</T><T center lang="en">{card.text}</T></> : <T look="small" center>{t('Cherche le terme anglais, puis touche la carte.', 'Think of the French term, then touch the card.')}</T>}
          </Pressable>
        </View>
        <View style={foot}>{turned ? <Row><Button style={{ flex: 1 }} kind="line" icon="rotate-ccw" title={t('À revoir', 'Again')} onPress={() => answer(false)} /><Button style={{ flex: 1 }} icon="check" title={t('Je savais', 'I knew it')} onPress={() => answer(true)} /></Row> : <Button title={t('Voir la réponse', 'See the answer')} onPress={() => setTurned(true)} />}</View>
      </>}
    </View>
  );
}
