import { router, useLocalSearchParams } from 'expo-router';
import { useEffect, useMemo, useRef, useState } from 'react';
import { BackHandler, KeyboardAvoidingView, Platform, ScrollView, type ScrollViewInstance, TextInput, View } from 'react-native';
import Animated, { FadeInDown, FadeInRight, ReduceMotion } from 'react-native-reanimated';
import { useSafeAreaInsets } from 'react-native-safe-area-context';
import { usePartNames } from '../../components/parts';
import { QuestionView } from '../../components/Quiz';
import { Any, BlockView, CodeBox, DataTable, Inset, Points, Rich, WithFormulas } from '../../components/Rich';
import { Bar, Button, Card, Icon, IconButton, Ring, Row, T } from '../../components/ui';
import { Block, Exercise, needed, placeOf, Question, Session, session, Step, Word } from '../../lib/content';
import { bad, good } from '../../lib/feel';
import { useT } from '../../lib/i18n';
import { same } from '../../lib/numbers';
import { finishPart, get, PartId, setError, useStore } from '../../lib/store';
import { SANS, useTheme } from '../../lib/theme';

type Screen =
  | { kind: 'read'; blocks: Block[] } | { kind: 'question'; q: Question; key: string } | { kind: 'hand'; step: Extract<Step, { type: 'calcul' }> }
  | { kind: 'exercise'; x: Exercise; i: number; of: number } | { kind: 'code'; step: Extract<Step, { type: 'code' }> } | { kind: 'words'; words: Word[] };

/** One idea, one question or one exercise at a time. */
function screens(x: Session, part: PartId): Screen[] {
  const at = (type: Step['type']) => x.etapes.map((e, i) => ({ e, i })).filter(({ e }) => e.type === type);
  const questions = ({ e, i }: { e: Step; i: number }): Screen[] => (e.type === 'quiz' ? e.questions.map((q, j) => ({ kind: 'question', q, key: `${x.id}|${i}|${j}` })) : []);
  if (part === 'debut') return questions(at('quiz')[0]);
  if (part === 'verifie') return questions(at('quiz').at(-1)!);
  if (part === 'rappel') {
    const out: Block[][] = [], blocks = (at('rappel')[0].e as Extract<Step, { type: 'rappel' }>).blocs;
    blocks.forEach((b) => { const last = out.at(-1); if (b.sources || !last) { if (!b.sources) out.push([b]); } else if (b.p !== undefined && (!last.every((y) => y.p !== undefined) || last.length > 1 || long(last[0].p) + long(b.p) > 420)) out.push([b]); else last.push(b); });
    return out.map((b) => ({ kind: 'read', blocks: b }));
  }
  if (part === 'calcul') return at('calcul').map(({ e }) => ({ kind: 'hand', step: e as Extract<Step, { type: 'calcul' }> }));
  if (part === 'code') return at('code').map(({ e }) => ({ kind: 'code', step: e as Extract<Step, { type: 'code' }> }));
  if (part === 'mots') return at('vocabulaire').map(({ e }) => ({ kind: 'words', words: (e as Extract<Step, { type: 'vocabulaire' }>).cartes }));
  return (x.exercices ?? []).map((e, i, all) => ({ kind: 'exercise', x: e, i: i + 1, of: all.length }));
}
const long = (p: Block['p']) => (p === undefined ? 0 : typeof p === 'string' ? p.length : 's' in p ? p.s.reduce((n, [, v]) => n + v.length, 0) : p.a.length);

export default function Play() {
  const { id, part } = useLocalSearchParams<{ id: string; part: PartId }>(), lang = useStore((s) => s.lang), x = session(lang, id);
  return x ? <WithFormulas list={x.F}><Player key={`${id}-${part}`} x={x} part={part} /></WithFormulas> : null;
}
function Player({ x, part }: { x: Session; part: PartId }) {
  const t = useT(), c = useTheme(), inset = useSafeAreaInsets(), names = usePartNames(), info = placeOf(x.id)?.info, parts: PartId[] = info ? needed(info) : [];
  const first = useMemo(() => screens(x, part), [x, part]);
  const [queue, setQueue] = useState<{ step: Screen; again: boolean }[]>(() => first.map((step) => ({ step, again: false })));
  const [at, setAt] = useState(0), [value, setValue] = useState<number | null>(null), [fields, setFields] = useState<Record<string, string>>({}), [shown, setShown] = useState(0), [locked, setLocked] = useState(false), [score, setScore] = useState({ ok: 0, n: 0 }), [leaving, setLeaving] = useState(false);
  const scroll = useRef<ScrollViewInstance>(null), over = at >= queue.length, now = queue[at], step = now?.step;

  useEffect(() => { scroll.current?.scrollTo({ y: 0, animated: false }); }, [at]);
  const close = () => { if (!over && at > 0 && !leaving) setLeaving(true); else router.back(); };
  useEffect(() => { const sub = BackHandler.addEventListener('hardwareBackPress', () => { if (leaving) setLeaving(false); else close(); return true; }); return () => sub.remove(); }, [at, over, leaving]);

  const next = (ok = 0, n = 0) => {
    const total = now.again ? score : { ok: score.ok + ok, n: score.n + n };
    setScore(total);
    if (at + 1 >= queue.length) finishPart(x.id, part, total);
    setValue(null); setFields({}); setShown(0); setLocked(false); setAt(at + 1);
  };
  const check = () => {
    if (step.kind !== 'question') return;
    const ok = value === step.q.reponse;
    setLocked(true); (ok ? good : bad)(); setError(step.key, !ok);
    if (!ok && !now.again) setQueue((q) => [...q, { step, again: true }]);          // a missed question comes back once, at the end
  };
  const handOk = step?.kind === 'hand' ? step.step.champs.filter((f) => same(fields[f.cle] ?? '', f, get().lang)).length : 0;

  const bar = (
    <Row style={{ paddingTop: inset.top + 8, paddingHorizontal: 12, paddingBottom: 8 }} gap={8}>
      <IconButton name="x" label={t('Fermer', 'Close')} onPress={close} /><Bar value={at / queue.length} color={c.blueFill} /><T look="label" style={{ minWidth: 44, textAlign: 'right', marginRight: 8 }}>{`${Math.min(at + 1, queue.length)}/${queue.length}`}</T>
    </Row>
  );
  const foot = { paddingHorizontal: 20, paddingTop: 14, paddingBottom: inset.bottom + 14, gap: 12 };

  if (over) {
    const order = [...parts.slice(parts.indexOf(part) + 1), ...parts], after = order.find((p) => !get().parts[x.id]?.[p]), v = score.n ? score.ok / score.n : 1;
    return (
      <View style={{ flex: 1, backgroundColor: c.bg, paddingTop: inset.top }}>
        <Animated.View entering={FadeInDown.reduceMotion(ReduceMotion.System)} style={{ flex: 1, alignItems: 'center', justifyContent: 'center', gap: 16, padding: 28 }}>
          <Ring size={150} value={v} color={c.good}>{score.n ? <T look="big">{`${score.ok}/${score.n}`}</T> : <Icon name="check" size={56} color={c.good} />}</Ring>
          <T look="big" center>{after ? t(`« ${names[part][0]} » : c’est fait`, `“${names[part][0]}”: done`) : t('Séance terminée', 'Session finished')}</T>
          <T center>{score.n && v < 0.7 ? t('Les questions manquées t’attendent dans « Réviser ». Tu peux aussi refaire cette partie.', 'The missed questions are waiting in “Review”. You can also do this part again.') : after ? t('Continue sur ta lancée, ou reviens plus tard.', 'Keep going, or come back later.') : t('Ses termes reviendront dans tes révisions.', 'Its terms will come back in your reviews.')}</T>
        </Animated.View>
        <View style={foot}>
          {after ? <Button title={t(`Suite : ${names[after][0]}`, `Next: ${names[after][0]}`)} onPress={() => router.replace({ pathname: '/session/play', params: { id: x.id, part: after } })} /> : null}
          <Button kind={after ? 'plain' : 'main'} title={t('Revenir à la séance', 'Back to the session')} onPress={() => router.back()} />
        </View>
      </View>
    );
  }

  const key = `${part}-${at}`, go = at + 1 >= queue.length ? t('Terminer', 'Finish') : t('Continuer', 'Continue');
  const field = { fontFamily: SANS, fontSize: 18, color: c.ink, backgroundColor: c.card, borderWidth: 2, borderRadius: 14, paddingHorizontal: 14, height: 54 };
  return (
    <KeyboardAvoidingView behavior={Platform.OS === 'ios' ? 'padding' : 'height'} style={{ flex: 1, backgroundColor: c.bg }}>
      {bar}
      <ScrollView ref={scroll} keyboardShouldPersistTaps="handled" contentContainerStyle={{ padding: 20, paddingTop: 12, flexGrow: 1, width: '100%', maxWidth: 640, alignSelf: 'center' }}>
        <Animated.View key={key} entering={FadeInRight.duration(220).reduceMotion(ReduceMotion.System)} style={{ gap: 18 }}>
          {now.again ? <T look="label" color="goldInk">{t('On y revient', 'One more try')}</T> : null}
          {step.kind === 'read' ? step.blocks.map((b, i) => <BlockView key={i} b={b} />)
            : step.kind === 'question' ? <QuestionView q={step.q} seed={step.key} value={value} setValue={setValue} locked={locked} />
            : step.kind === 'words' ? <Words words={step.words} />
            : step.kind === 'code' ? <CodeStep step={step.step} />
            : step.kind === 'hand' ? <>
              <Rich x={step.step.intro} /><DataTable x={step.step.donnees} />
              {step.step.champs.map((f) => { const ok = same(fields[f.cle] ?? '', f, get().lang); return (
                <View key={f.cle} style={{ gap: 6 }}><Rich x={f.libelle} look="small" color="ink" />
                  <TextInput value={fields[f.cle] ?? ''} editable={!locked} onChangeText={(v) => setFields((o) => ({ ...o, [f.cle]: v }))} inputMode="decimal" keyboardType="numbers-and-punctuation" accessibilityLabel={typeof f.libelle === 'string' ? f.libelle : t('Ta réponse', 'Your answer')} placeholder={t('Ta réponse', 'Your answer')} placeholderTextColor={c.muted} style={[field, { borderColor: locked ? (ok ? c.good : c.bad) : c.line, backgroundColor: locked ? (ok ? c.goodSoft : c.badSoft) : c.card }]} />
                  {locked && !ok ? <T look="small" color="bad">{t('Attendu : ', 'Expected: ') + f.valeur.toLocaleString(get().lang === 'fr' ? 'fr-FR' : 'en-US', { maximumFractionDigits: 6 })}</T> : null}
                </View>); })}
              {locked ? <View style={{ gap: 12, borderTopWidth: 1, borderColor: c.line, paddingTop: 16 }}><T look="head">{t('La solution', 'The solution')}</T>{step.step.solution.map((s, i) => <Any key={i} x={s} />)}</View> : null}
            </>
            : <>
              <Row gap={8}><T look="label" color="blue">{`${step.i} / ${step.of}`}</T><T look="label">{step.x.niveau === 'fondamental' ? t('Les bases', 'The basics') : step.x.niveau === 'intermediaire' ? t('Intermédiaire', 'Intermediate') : t('Avancé', 'Advanced')}</T></Row>
              <Rich x={step.x.titre} look="question" /><Rich x={step.x.enonce} />
              {shown ? <View style={{ gap: 12, borderTopWidth: 1, borderColor: c.line, paddingTop: 16 }}><T look="head">{t('La correction', 'The solution')}</T><Points items={step.x.corrige.slice(0, shown)} />{shown >= step.x.corrige.length ? <Card tone="soft"><Inset by={36}><Rich x={step.x.feedback} /></Inset></Card> : null}</View>
                : <T look="small">{t('Cherche sur une feuille, puis découvre la correction étape par étape.', 'Work on paper, then reveal the solution step by step.')}</T>}
            </>}
        </Animated.View>
      </ScrollView>
      {leaving ? (
        <View style={[foot, { backgroundColor: c.goldSoft }]}><T look="strong">{t('Quitter cette partie ? Elle recommencera au début.', 'Leave this part? It will start again from the beginning.')}</T><Row><Button style={{ flex: 1 }} kind="line" title={t('Quitter', 'Leave')} onPress={() => router.back()} /><Button style={{ flex: 1 }} title={t('Rester', 'Stay')} onPress={() => setLeaving(false)} /></Row></View>
      ) : step.kind === 'question' && locked ? (
        <View accessibilityLiveRegion="polite" style={[foot, { backgroundColor: value === step.q.reponse ? c.goodSoft : c.badSoft }]}><Row><Icon name={value === step.q.reponse ? 'check-circle' : 'rotate-ccw'} color={value === step.q.reponse ? c.good : c.bad} /><T look="strong" color={value === step.q.reponse ? 'good' : 'bad'}>{value === step.q.reponse ? t('Exact', 'Correct') : t('Pas encore', 'Not yet')}</T></Row><Button title={go} onPress={() => next(value === step.q.reponse ? 1 : 0, 1)} /></View>
      ) : (
        <View style={foot}>
          {step.kind === 'question' ? <Button title={t('Vérifier', 'Check')} disabled={value === null} onPress={check} />
            : step.kind === 'hand' ? (locked ? <Button title={go} onPress={() => next(handOk, step.step.champs.length)} /> : <Button title={t('Vérifier', 'Check')} disabled={!Object.values(fields).some((v) => v.trim())} onPress={() => { setLocked(true); (handOk === step.step.champs.length ? good : bad)(); }} />)
            : step.kind === 'exercise' ? (shown < step.x.corrige.length ? <Row><Button style={{ flex: 1 }} title={shown ? t('Étape suivante', 'Next step') : t('Voir la première étape', 'See the first step')} onPress={() => { setShown(shown + 1); setTimeout(() => scroll.current?.scrollToEnd({ animated: true }), 120); }} /></Row>
              : <Row><Button style={{ flex: 1, paddingHorizontal: 10 }} kind="line" title={t('À retravailler', 'Needs work')} onPress={() => next(0, 1)} /><Button style={{ flex: 1, paddingHorizontal: 10 }} title={t('J’avais trouvé', 'I had it right')} onPress={() => next(1, 1)} /></Row>)
            : <Button title={go} onPress={() => next()} />}
        </View>
      )}
    </KeyboardAvoidingView>
  );
}
function Words({ words }: { words: Word[] }) {
  const t = useT(), lang = useStore((s) => s.lang);
  return <><T look="title">{t('Le terme, puis la phrase', 'The term, then a sentence')}</T>{words.map((w) => <Card key={w.en} style={{ gap: 4 }}><T look="label">{lang === 'fr' ? w.fr : w.en}</T><T look="head" color="blue">{lang === 'fr' ? w.en : w.fr}</T><T lang="en">{w.phrase}</T></Card>)}<T look="small">{t('Tu les retrouveras dans « Réviser ».', 'You will find them again in “Review”.')}</T></>;
}
function CodeStep({ step }: { step: Extract<Step, { type: 'code' }> }) {
  const t = useT(), [hints, setHints] = useState(0), [answer, setAnswer] = useState(false);
  return (
    <>
      <Card tone="soft"><Inset by={36}><T look="small" color="ink">{t('Lis l’énoncé ici, puis écris et teste ton code sur un ordinateur, sur le site Actu-Basics.', 'Read the task here, then write and test your code on a computer, on the Actu-Basics site.')}</T></Inset></Card>
      <T look="head">{t('L’énoncé', 'The task')}</T>{step.enonce.map((b, i) => <BlockView key={i} b={b} />)}
      {step.fonctions.map((f) => <Card key={f.signature}><Inset by={36}><CodeBox text={f.signature} /><Rich x={f.role} look="strong" /><T look="label">{t('Reçoit', 'Takes')}</T><Rich x={f.recoit} look="small" color="text" /><T look="label">{t('Renvoie', 'Returns')}</T><Rich x={f.renvoie} look="small" color="text" /><Rich x={f.exemple} look="small" /></Inset></Card>)}
      <T look="head">{t('Un exemple résolu', 'A worked example')}</T><Rich x={step.exemple.texte} /><CodeBox text={step.exemple.python} /><Points items={step.exemple.explication} />
      <T look="head">{t('Indices', 'Hints')}</T>{hints ? <Points items={step.indices.slice(0, hints)} /> : null}
      {hints < step.indices.length ? <Button kind="line" icon="help-circle" title={hints ? t('Un autre indice', 'Another hint') : t('Voir un indice', 'See a hint')} onPress={() => setHints(hints + 1)} /> : null}
      {answer ? <><T look="head">{t('La solution', 'The solution')}</T><CodeBox text={step.solution.python} /><Points items={step.solution.explication} /></> : <Button kind="line" icon="eye" title={t('Voir la solution', 'See the solution')} onPress={() => setAnswer(true)} />}
    </>
  );
}
