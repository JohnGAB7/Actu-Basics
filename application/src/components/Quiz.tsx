// One question with its choices, then why: used in the sessions and to take up missed questions again.
import { useMemo } from 'react';
import { Pressable, View } from 'react-native';
import type { Question as Q } from '../lib/content';
import { tick } from '../lib/feel';
import { useT } from '../lib/i18n';
import { useTheme } from '../lib/theme';
import { Display, Inset, Rich } from './Rich';
import { Icon, Row, T } from './ui';

/** Same order every time for the same question, so that nothing moves when the screen is drawn again. */
function order(n: number, seed: string): number[] {
  let h = 7; for (const ch of seed) h = (h * 31 + ch.charCodeAt(0)) >>> 0;
  const out = Array.from({ length: n }, (_, i) => i);
  for (let i = n - 1; i > 0; i--) { h = (h * 1103515245 + 12345) >>> 0; const j = (h >>> 8) % (i + 1); [out[i], out[j]] = [out[j], out[i]]; }
  return out;
}
export function QuestionView({ q, seed, value, setValue, locked }: { q: Q; seed: string; value: number | null; setValue: (n: number) => void; locked: boolean }) {
  const c = useTheme(), list = useMemo(() => order(q.options.length, seed), [seed]);
  return (
    <>
      <Rich x={q.q} look="question" />
      <View style={{ gap: 10 }}>{list.map((i) => {
        const on = value === i, right = locked && i === q.reponse, wrong = locked && on && !right;
        return (
          <Pressable key={i} accessibilityRole="radio" accessibilityState={{ checked: on }} disabled={locked} onPress={() => { tick(); setValue(i); }} style={{ padding: 16, borderRadius: 18, borderWidth: 2, flexDirection: 'row', alignItems: 'center', gap: 10, borderColor: right ? c.good : wrong ? c.bad : on ? c.blueFill : c.line, backgroundColor: right ? c.goodSoft : wrong ? c.badSoft : on ? c.blueSoft : c.card }}>
            <Inset by={right || wrong ? 66 : 36}><Rich x={q.options[i]} look="strong" style={{ flex: 1 }} /></Inset>{right ? <Icon name="check" color={c.good} /> : wrong ? <Icon name="x" color={c.bad} /> : null}
          </Pressable>);
      })}</View>
      {locked ? <Why q={q} missed={value !== q.reponse} /> : null}
    </>
  );
}
function Why({ q, missed }: { q: Q; missed: boolean }) {
  const t = useT(), c = useTheme(), w = q.pourquoi;
  return (
    <View style={{ gap: 12, borderTopWidth: 1, borderColor: c.line, paddingTop: 16 }}>
      <T look="head">{t('Pourquoi', 'Why')}</T>
      <Rich x={w.rappel} /><Display x={w.formule} />
      <T look="label">{t('Exemple', 'Example')}</T><Rich x={w.exemple} />
      {w.piege ? <><Row gap={8}><Icon name="alert-triangle" size={16} color={missed ? c.bad : c.goldInk} /><T look="label" color={missed ? 'bad' : 'goldInk'}>{t('Le piège', 'The trap')}</T></Row><Rich x={w.piege} /></> : null}
    </View>
  );
}
