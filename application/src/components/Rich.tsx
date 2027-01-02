// Texts with formulas, drawn by the phone itself: no web page, no connection.
import { createContext, ReactNode, useContext, useMemo } from 'react';
import { ScrollView, StyleProp, Text, TextStyle, useWindowDimensions, View, ViewStyle } from 'react-native';
import Svg, { Path } from 'react-native-svg';
import type { Atom, Block, Data, Display, Formula, Rich as RichText } from '../lib/content';
import { pathOf } from '../lib/glyphs';
import { MONO, SANS, SEMI, Theme, useTheme } from '../lib/theme';
import { Icon, IconName, Row, T } from './ui';

/** The formulas of the open session or sheet. */
const Formulas = createContext<Formula[]>([]);
export const WithFormulas = ({ list, children }: { list: Formula[]; children: ReactNode }) => <Formulas.Provider value={list}>{children}</Formulas.Provider>;
/** Width left for a text on the screen, inside a card or not. */
const Room = createContext(0);
export const Inset = ({ by, children }: { by: number; children: ReactNode }) => <Room.Provider value={useContext(Room) + by}>{children}</Room.Provider>;
export const useRoom = () => Math.min(useWindowDimensions().width, 640) - 40 - useContext(Room);

const LOOK = {
  body: { size: 16, line: 25, font: SANS, color: 'text' }, strong: { size: 16, line: 24, font: SEMI, color: 'ink' }, small: { size: 14, line: 21, font: SANS, color: 'muted' },
  question: { size: 20, line: 29, font: SEMI, color: 'ink' }, label: { size: 13, line: 18, font: SEMI, color: 'muted' },
} as const;
export type Look = keyof typeof LOOK;
const MATH = 'SourceSerif4_400Regular', MATH_I = 'SourceSerif4_400Regular_Italic';
function runStyle(kind: string, size: number, c: Theme): TextStyle {
  if (kind === 'c') return { fontFamily: MONO, fontSize: size * 0.9, backgroundColor: c.soft, color: c.ink };
  if (kind[0] === 'v') return { fontFamily: MATH_I, fontSize: size * 1.1 };
  if (kind[0] === 'n') return { fontFamily: MATH, fontSize: size * 1.07 };
  return { fontFamily: kind.includes('b') ? SEMI : kind === 'i' ? 'Inter_400Regular_Italic' : undefined, fontStyle: kind === 'bi' ? 'italic' : undefined, color: kind.includes('b') ? c.ink : undefined };
}
/** French punctuation never starts a line alone. */
const tidy = (x: string) => x.replace(/« /g, '«\u00a0').replace(/ ([»:;!?%€])/g, '\u00a0$1');
const clean = (s: TextStyle): TextStyle => Object.fromEntries(Object.entries(s).filter(([, v]) => v !== undefined));

/** One formula. Its box stops at the base line of the text; what hangs below is drawn outside it. */
function Sign({ f, em, color, room }: { f: Formula; em: number; color: string; room: number }) {
  const k = Math.min(em, (room / f[0]) * 1000) / 1000, w = f[0] * k, h = Math.max(1, f[1] * k), d = Math.max(0, f[2] * k);
  return (
    <View style={{ width: w, height: h, marginBottom: d }}>
      <View style={{ position: 'absolute', top: 0, left: 0, width: w, height: h + d }}><Svg width={w} height={h + d} viewBox={`0 ${-f[1]} ${f[0]} ${f[1] + f[2]}`}><Path d={pathOf(f)} fill={color} /></Svg></View>
    </View>
  );
}

export function Rich({ x, look = 'body', color, center, style }: { x: RichText; look?: Look; color?: string; center?: boolean; style?: StyleProp<ViewStyle> }) {
  const c = useTheme(), F = useContext(Formulas), room = useRoom(), l = LOOK[look], tone = color ? ((c as unknown as Record<string, string>)[color] ?? color) : c[l.color];
  const base: TextStyle = { fontFamily: l.font, fontSize: l.size, lineHeight: l.line, color: tone, textAlign: center ? 'center' : undefined };
  const run = (kind: string) => { const s = clean(runStyle(kind, l.size, c)); return color && kind !== 'c' ? { ...s, color: tone } : s; };
  if (typeof x === 'string') return <Text style={[base, style as TextStyle]}>{tidy(x)}</Text>;
  if ('s' in x) return <Text style={[base, style as TextStyle]}>{x.s.map(([k, v], i) => <Text key={i} style={run(k)}>{tidy(v)}</Text>)}</Text>;
  const gap = (i: number) => (x.g?.[i] ?? 0.26) * l.size;
  const atom = (a: Atom, i: number) => (typeof a === 'number' ? (F[a] ? <Sign key={i} f={F[a]} em={l.size * 1.12} color={tone} room={room} /> : null) : <Text key={i} style={[base, run(a[0]), { lineHeight: l.line }, /^(i|bi|v)/.test(a[0]) && { paddingRight: 2, marginRight: -2 }]}>{a[1]}</Text>);
  return (
    <View accessible accessibilityLabel={x.a} style={[{ flexDirection: 'row', flexWrap: 'wrap', alignItems: 'baseline', justifyContent: center ? 'center' : 'flex-start', rowGap: 3 }, style]}>
      {x.w.map((word, i) => (gap(i) < 0
        ? [<Word key={i} gap={0}>{word.map(atom)}</Word>, <View key={`n${i}`} style={{ width: '100%', height: 0 }} />]
        : <Word key={i} gap={gap(i)}>{word.map(atom)}</Word>))}
    </View>
  );
}
const Word = ({ gap, children }: { gap: number; children: ReactNode }) => <View style={{ flexDirection: 'row', alignItems: 'baseline', marginRight: gap, maxWidth: '100%' }}>{children}</View>;

/** A formula on its own line, in its box. It goes to the next line on a narrow phone, and slides if one piece is still too wide. */
export function Display({ x, color, bare }: { x: Display; color?: string; bare?: boolean }) {
  const c = useTheme(), F = useContext(Formulas), room = useRoom() - (bare ? 0 : 28), tone = color ?? c.ink, em = 18.5;
  const wide = x.f.some((l) => l.some(([, n]) => F[n] && F[n][0] * em / 1000 > room / 0.74));
  const lines = <View style={{ gap: 10, alignItems: wide ? 'flex-start' : 'center' }}>{x.f.map((l, i) => (
    <View key={i} style={{ flexDirection: 'row', flexWrap: 'wrap', alignItems: 'baseline', justifyContent: 'center', rowGap: 6 }}>{l.map(([g, n], j) => F[n] && <View key={j} style={{ marginLeft: g * em, flexDirection: 'row', alignItems: 'baseline' }}><Sign f={F[n]} em={wide ? em * 0.86 : em} color={tone} room={wide ? 1e6 : room} /></View>)}</View>))}</View>;
  const box: ViewStyle = bare ? { paddingVertical: 4 } : { backgroundColor: c.blueSoft, borderRadius: 14, padding: 14 };
  return <View accessible accessibilityLabel={x.a} style={box}>{wide ? <ScrollView horizontal showsHorizontalScrollIndicator contentContainerStyle={{ paddingBottom: 8 }}>{lines}</ScrollView> : lines}</View>;
}
export const isDisplay = (x: RichText | Display): x is Display => typeof x === 'object' && 'f' in x;
/** A text or a formula. */
export const Any = ({ x, look }: { x: RichText | Display; look?: Look }) => (isDisplay(x) ? <Display x={x} /> : <Rich x={x} look={look} />);

export function Points({ items, icon, color, look }: { items: RichText[]; icon?: IconName; color?: string; look?: Look }) {
  const c = useTheme();
  return <Inset by={30}><View style={{ gap: 10 }}>{items.map((x, i) => <Row key={i} gap={10} style={{ alignItems: 'flex-start' }}><View style={{ width: 20, paddingTop: 4, alignItems: 'center' }}>{icon ? <Icon name={icon} size={16} color={color ?? c.blue} /> : <T look="label" color={color ?? c.blue} style={{ lineHeight: 18 }}>{i + 1}</T>}</View><Rich x={x} look={look} style={{ flex: 1 }} /></Row>)}</View></Inset>;
}

const CHAR = 7.6;
const size = (x: RichText, F: Formula[]): number => (typeof x === 'string' ? x.length * CHAR : 's' in x ? x.s.reduce((n, [, v]) => n + v.length * CHAR, 0) : x.w.reduce((n, w) => n + 5 + w.reduce<number>((m, a) => m + (typeof a === 'number' ? (F[a]?.[0] ?? 0) * 0.0165 : a[1].length * CHAR), 0), 0));
/** Table: fills the screen when it can, slides sideways when it has too many columns. */
export function Table({ head, rows }: { head?: RichText[]; rows: RichText[][] }) {
  const c = useTheme(), F = useContext(Formulas), room = useRoom(), all = head ? [head, ...rows] : rows, n = Math.max(...all.map((r) => r.length));
  const widths = useMemo(() => {
    const want = Array.from({ length: n }, (_, j) => Math.max(...all.map((r) => (r[j] === undefined ? 0 : size(r[j], F)))) + 24);
    const word = (x: RichText | undefined) => (x === undefined ? 0 : typeof x === 'string' ? Math.max(...x.split(/[\s-]/).map((v) => v.length)) * CHAR : 's' in x ? Math.max(...x.s.flatMap(([, v]) => v.split(/[\s-]/).map((y) => y.length))) * CHAR : Math.max(...x.w.map((w) => size({ w: [w], a: '' }, F)))) + 24;
    const total = want.reduce((a, b) => a + b, 0);
    if (total <= room) return want.map((w) => w * room / total);
    const least = want.map((w, j) => Math.min(w, Math.max(Math.min(190, Math.max(...all.map((r) => word(r[j])))), n <= 2 ? 96 : n === 3 ? 84 : Math.min(190, Math.max(84, w))))), free = room - least.reduce((a, b) => a + b, 0);
    if (n <= 3 && free > 0) { const more = want.map((w, j) => w - least[j]), sum = more.reduce((a, b) => a + b, 0); return least.map((w, j) => w + free * more[j] / sum); }
    return want.map((w) => Math.min(w, 190));
  }, [head, rows, room]);
  const wide = widths.reduce((a, b) => a + b, 0) > room + 1;
  const body = <View style={{ borderRadius: 14, borderWidth: 1, borderColor: c.line, overflow: 'hidden' }}>{all.map((r, i) => (
    <View key={i} style={{ flexDirection: 'row', backgroundColor: head && i === 0 ? c.soft : i % 2 ? c.card : c.bg, borderTopWidth: i ? 1 : 0, borderColor: c.line }}>{widths.map((w, j) => <View key={j} style={{ width: w - (j === n - 1 && !wide ? 2 : 0), paddingHorizontal: 10, paddingVertical: 9, justifyContent: 'center' }}>{r[j] === undefined ? null : <Cell x={r[j]} width={w - 20} head={!!head && i === 0} />}</View>)}</View>))}</View>;
  return wide ? <ScrollView horizontal showsHorizontalScrollIndicator contentContainerStyle={{ paddingBottom: 8 }}>{body}</ScrollView> : body;
}
const Cell = ({ x, width, head }: { x: RichText; width: number; head: boolean }) => <Inset by={Math.max(0, useRoom() - width)}><Rich x={x} look={head ? 'label' : 'small'} color={head ? 'ink' : 'text'} /></Inset>;

export function CodeBox({ text }: { text: string }) {
  const c = useTheme();
  return <ScrollView horizontal showsHorizontalScrollIndicator style={{ backgroundColor: c.code, borderRadius: 14 }} contentContainerStyle={{ padding: 14 }}><Text selectable style={{ fontFamily: MONO, fontSize: 13, lineHeight: 20, color: c.codeText }}>{text}</Text></ScrollView>;
}
export const Note = ({ x }: { x: RichText }) => { const c = useTheme(); return <View style={{ backgroundColor: c.goldSoft, borderRadius: 14, padding: 14, flexDirection: 'row', gap: 10 }}><View style={{ paddingTop: 3 }}><Icon name="alert-triangle" size={17} color={c.goldInk} /></View><Inset by={56}><Rich x={x} look="body" color="text" style={{ flex: 1 }} /></Inset></View>; };
export const DataTable = ({ x }: { x: Data }) => <Table head={x.entetes} rows={x.lignes} />;
export const BlockView = ({ b }: { b: Block }) => (b.p !== undefined ? <Rich x={b.p} /> : b.formule ? <Display x={b.formule} /> : b.note !== undefined ? <Note x={b.note} /> : b.donnees ? <DataTable x={b.donnees} /> : null);
