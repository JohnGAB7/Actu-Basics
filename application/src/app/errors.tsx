import { router } from 'expo-router';
import { useRef, useState } from 'react';
import { ScrollView, type ScrollViewInstance, View } from 'react-native';
import { useSafeAreaInsets } from 'react-native-safe-area-context';
import { QuestionView } from '../components/Quiz';
import { WithFormulas } from '../components/Rich';
import { Bar, Button, Icon, IconButton, Ring, Row, T } from '../components/ui';
import { Question, Session, session } from '../lib/content';
import { bad, good } from '../lib/feel';
import { useT } from '../lib/i18n';
import { countActivity, get, setError, useStore } from '../lib/store';
import { useTheme } from '../lib/theme';

type Item = { key: string; x: Session; q: Question };
/** Missed questions, oldest first, ten at a time. */
function load(): Item[] {
  const s = get();
  return Object.entries(s.errors).sort((a, b) => a[1].localeCompare(b[1])).flatMap(([key]) => {
    const [id, i, j] = key.split('|'), x = session(s.lang, id), e = x?.etapes[Number(i)], q = e?.type === 'quiz' ? e.questions[Number(j)] : undefined;
    return x && q ? [{ key, x, q }] : [];
  }).slice(0, 10);
}
export default function Errors() {
  const t = useT(), c = useTheme(), inset = useSafeAreaInsets(), [list] = useState(load), [at, setAt] = useState(0), [value, setValue] = useState<number | null>(null), [locked, setLocked] = useState(false), [ok, setOk] = useState(0), scroll = useRef<ScrollViewInstance>(null), now = list[at]; useStore((s) => s.lang);
  const foot = { paddingHorizontal: 20, paddingTop: 14, paddingBottom: inset.bottom + 14 };
  if (!now) return (
    <View style={{ flex: 1, backgroundColor: c.bg }}><View style={{ flex: 1, alignItems: 'center', justifyContent: 'center', gap: 16, padding: 28 }}><Ring size={150} value={list.length ? ok / list.length : 1} color={c.good}>{list.length ? <T look="big">{`${ok}/${list.length}`}</T> : <Icon name="check" size={52} color={c.good} />}</Ring><T look="big" center>{t('C’est revu', 'Reviewed')}</T><T center>{ok < list.length ? t('Les questions encore manquées reviendront ici.', 'The questions still missed will come back here.') : t('Plus rien à reprendre dans cette série.', 'Nothing left to take again in this set.')}</T></View><View style={foot}><Button title={t('Fermer', 'Close')} onPress={() => router.back()} /></View></View>);
  return (
    <WithFormulas list={now.x.F}>
      <View style={{ flex: 1, backgroundColor: c.bg }}>
        <Row style={{ paddingTop: inset.top + 8, paddingHorizontal: 12, paddingBottom: 8 }} gap={8}><IconButton name="x" label={t('Fermer', 'Close')} onPress={() => router.back()} /><Bar value={at / list.length} color={c.blueFill} /><T look="label" style={{ minWidth: 44, textAlign: 'right', marginRight: 8 }}>{`${at + 1}/${list.length}`}</T></Row>
        <ScrollView ref={scroll} contentContainerStyle={{ padding: 20, gap: 18, width: '100%', maxWidth: 640, alignSelf: 'center' }}><T look="label">{now.x.titre}</T><QuestionView key={now.key} q={now.q} seed={`${now.key}r`} value={value} setValue={setValue} locked={locked} /></ScrollView>
        <View style={foot}>{locked ? <Button title={t('Continuer', 'Continue')} onPress={() => { if (at + 1 >= list.length) countActivity(); setValue(null); setLocked(false); setAt(at + 1); scroll.current?.scrollTo({ y: 0, animated: false }); }} />
          : <Button title={t('Vérifier', 'Check')} disabled={value === null} onPress={() => { const right = value === now.q.reponse; setLocked(true); setError(now.key, !right); if (right) setOk(ok + 1); (right ? good : bad)(); }} />}</View>
      </View>
    </WithFormulas>
  );
}
