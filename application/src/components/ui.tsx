import Feather from '@expo/vector-icons/Feather';
import { ComponentProps, ReactNode } from 'react';
import { ActivityIndicator, Pressable, ScrollView, StyleProp, StyleSheet, Text, TextStyle, View, ViewStyle } from 'react-native';
import { useSafeAreaInsets } from 'react-native-safe-area-context';
import Svg, { Circle } from 'react-native-svg';
import { tick } from '../lib/feel';
import { useT } from '../lib/i18n';
import { NIGHT, SANS, SEMI, SERIF, Theme, useTheme } from '../lib/theme';

export type IconName = ComponentProps<typeof Feather>['name'];
export const Icon = ({ name, size = 20, color }: { name: IconName; size?: number; color?: string }) => <Feather name={name} size={size} color={color ?? useTheme().ink} />;

const SIZE = {
  big: { fontFamily: SERIF, fontSize: 30, lineHeight: 37 }, title: { fontFamily: SERIF, fontSize: 23, lineHeight: 30 }, head: { fontFamily: SERIF, fontSize: 19, lineHeight: 26 },
  body: { fontFamily: SANS, fontSize: 16, lineHeight: 25 }, strong: { fontFamily: SEMI, fontSize: 16, lineHeight: 24 }, small: { fontFamily: SANS, fontSize: 14, lineHeight: 20 },
  label: { fontFamily: SEMI, fontSize: 13, lineHeight: 18 },
} satisfies Record<string, TextStyle>;
type Look = keyof typeof SIZE;
/** French punctuation never starts a line alone. */
const tidy = (x: ReactNode): ReactNode => (typeof x === 'string' ? x.replace(/« /g, '«\u00a0').replace(/ ([»:;!?])/g, '\u00a0$1') : Array.isArray(x) ? x.map(tidy) : x);
export function T({ look = 'body', color, center, style, children, lang, ...rest }: { look?: Look; color?: keyof Theme | string; center?: boolean; lang?: string; style?: StyleProp<TextStyle>; children: ReactNode } & ComponentProps<typeof Text>) {
  const c = useTheme();
  const base = look === 'big' || look === 'title' || look === 'head' ? c.ink : look === 'small' || look === 'label' ? c.muted : c.text;
  return <Text accessibilityLanguage={lang} {...rest} style={[SIZE[look], { color: color ? ((c as Record<string, unknown>)[color] as string) ?? color : base }, center && { textAlign: 'center' }, style]}>{tidy(children)}</Text>;
}

/** What scrolls never runs into the hour and the battery. */
export function UnderStatusBar() { const c = useTheme(); return <View style={{ position: 'absolute', top: 0, left: 0, right: 0, height: useSafeAreaInsets().top, backgroundColor: c.bg }} />; }
export function Screen({ children, footer, top = true, pad = 20 }: { children: ReactNode; footer?: ReactNode; top?: boolean; pad?: number }) {
  const c = useTheme(), inset = useSafeAreaInsets();
  return (
    <View style={{ flex: 1, backgroundColor: c.bg }}>
      <ScrollView keyboardShouldPersistTaps="handled" contentContainerStyle={{ padding: pad, paddingTop: (top ? inset.top : 0) + 16, paddingBottom: 32, gap: 16, width: '100%', maxWidth: 640, alignSelf: 'center' }}>{children}</ScrollView>
      {top ? <UnderStatusBar /> : null}
      {footer ? <View style={{ paddingHorizontal: 20, paddingTop: 12, paddingBottom: inset.bottom + 14, backgroundColor: c.bg, borderTopWidth: StyleSheet.hairlineWidth, borderColor: c.line }}>{footer}</View> : null}
    </View>
  );
}

export function Card({ children, style, onPress, tone, label }: { children: ReactNode; style?: StyleProp<ViewStyle>; onPress?: () => void; tone?: 'main' | 'soft' | 'gold'; label?: string }) {
  const c = useTheme();
  const look: ViewStyle = { borderRadius: 20, padding: 18, gap: 8, backgroundColor: tone === 'main' ? NIGHT.bg : tone === 'soft' ? c.blueSoft : tone === 'gold' ? c.goldSoft : c.card, borderWidth: tone ? 0 : 1, borderColor: c.line };
  if (!onPress) return <View style={[look, style]}>{children}</View>;
  return <Pressable accessibilityRole="button" accessibilityLabel={label} onPress={onPress} style={({ pressed }) => [look, style, pressed && { opacity: 0.85, transform: [{ scale: 0.99 }] }]}>{children}</Pressable>;
}

export function Button({ title, onPress, kind = 'main', icon, disabled, busy, style }: { title: string; onPress: () => void; kind?: 'main' | 'line' | 'plain' | 'gold'; icon?: IconName; disabled?: boolean; busy?: boolean; style?: StyleProp<ViewStyle> }) {
  const c = useTheme();
  const bg = kind === 'main' ? c.main : kind === 'gold' ? c.gold : 'transparent', fg = kind === 'main' ? c.onMain : kind === 'gold' ? '#0B1B33' : c.ink;
  return (
    <Pressable accessibilityRole="button" accessibilityState={{ disabled: !!disabled || !!busy }} disabled={disabled || busy} onPress={() => { tick(); onPress(); }}
      style={({ pressed }) => [{ minHeight: kind === 'plain' ? 44 : 54, borderRadius: 27, paddingHorizontal: 22, flexDirection: 'row', gap: 10, alignItems: 'center', justifyContent: 'center', backgroundColor: bg, borderWidth: kind === 'line' ? 1.5 : 0, borderColor: c.line, opacity: disabled ? 0.4 : pressed ? 0.8 : 1 }, style]}>
      {busy ? <ActivityIndicator color={fg} /> : icon ? <Icon name={icon} color={fg} /> : null}
      <Text style={{ fontFamily: SEMI, fontSize: 16, color: fg, textAlign: 'center', flexShrink: 1 }}>{title}</Text>
    </Pressable>
  );
}

export function Pill({ title, on, onPress, icon }: { title: string; on?: boolean; onPress: () => void; icon?: IconName }) {
  const c = useTheme();
  return (
    <Pressable accessibilityRole="button" accessibilityState={{ selected: !!on }} onPress={() => { tick(); onPress(); }} style={{ minHeight: 44, minWidth: 52, paddingHorizontal: 16, borderRadius: 22, flexDirection: 'row', gap: 8, alignItems: 'center', justifyContent: 'center', backgroundColor: on ? c.main : c.card, borderWidth: 1, borderColor: on ? c.main : c.line }}>
      {icon ? <Icon name={icon} size={16} color={on ? c.onMain : c.ink} /> : null}
      <Text style={{ fontFamily: SEMI, fontSize: 15, color: on ? c.onMain : c.ink }}>{title}</Text>
    </Pressable>
  );
}

export function IconButton({ name, label, onPress, color, tone }: { name: IconName; label: string; onPress: () => void; color?: string; tone?: boolean }) {
  const c = useTheme();
  return <Pressable accessibilityRole="button" accessibilityLabel={label} onPress={() => { tick(); onPress(); }} hitSlop={6} style={({ pressed }) => ({ width: 44, height: 44, borderRadius: 22, alignItems: 'center', justifyContent: 'center', backgroundColor: tone ? c.soft : 'transparent', opacity: pressed ? 0.6 : 1 })}><Icon name={name} color={color ?? c.ink} size={22} /></Pressable>;
}

export function Bar({ value, height = 8, color, track }: { value: number; height?: number; color?: string; track?: string }) {
  const c = useTheme(), v = Math.max(0, Math.min(1, value));
  return <View accessibilityRole="progressbar" accessibilityValue={{ min: 0, max: 100, now: Math.round(v * 100) }} style={{ height, borderRadius: height, backgroundColor: track ?? c.soft, overflow: 'hidden', flexGrow: 1 }}><View style={{ width: `${v * 100}%`, height, borderRadius: height, backgroundColor: color ?? c.gold }} /></View>;
}

export function Ring({ value, size = 74, children, track, color }: { value: number; size?: number; children?: ReactNode; track?: string; color?: string }) {
  const c = useTheme(), w = 7, r = (size - w) / 2, len = 2 * Math.PI * r;
  return (
    <View style={{ width: size, height: size, alignItems: 'center', justifyContent: 'center' }}>
      <Svg width={size} height={size} style={{ position: 'absolute', transform: [{ rotate: '-90deg' }] }}>
        <Circle cx={size / 2} cy={size / 2} r={r} stroke={track ?? c.soft} strokeWidth={w} fill="none" />
        {value > 0 ? <Circle cx={size / 2} cy={size / 2} r={r} stroke={color ?? c.gold} strokeWidth={w} fill="none" strokeLinecap="round" strokeDasharray={`${len * Math.min(1, value)} ${len}`} /> : null}
      </Svg>
      {children}
    </View>
  );
}

export const Row = ({ children, style, gap = 12 }: { children: ReactNode; style?: StyleProp<ViewStyle>; gap?: number }) => <View style={[{ flexDirection: 'row', alignItems: 'center', gap }, style]}>{children}</View>;

export function Head({ title, onBack, right }: { title?: string; onBack: () => void; right?: ReactNode }) {
  const t = useT();
  return <Row style={{ marginLeft: -12, minHeight: 44 }} gap={4}><IconButton name="arrow-left" label={t('Retour', 'Back')} onPress={onBack} /><View style={{ flex: 1 }}>{title ? <T look="label">{title}</T> : null}</View>{right}</Row>;
}
