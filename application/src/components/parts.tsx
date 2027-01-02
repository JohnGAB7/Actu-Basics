// Names and icons of the parts of a session and of the paths, and the cards used on several screens.
import { router } from 'expo-router';
import { Image, Pressable, View } from 'react-native';
import { catalogue, doneParts, isDone, needed, PartName, poster, SessionInfo, Video } from '../lib/content';
import { useT } from '../lib/i18n';
import { PathId, useStore } from '../lib/store';
import { NIGHT, useTheme } from '../lib/theme';
import { Card, Icon, IconName, Ring, Row, T } from './ui';

export const usePartNames = (): Record<PartName, [title: string, about: string, icon: IconName]> => {
  const t = useT();
  return {
    debut: [t('Se situer', 'Where you stand'), t('Quelques questions sur les bases', 'A few questions on the basics'), 'compass'],
    rappel: [t('Comprendre', 'Understand'), t('Les définitions et les formules', 'Definitions and formulas'), 'book-open'],
    verifie: [t('Vérifier', 'Check'), t('Une question à la fois', 'One question at a time'), 'check-square'],
    calcul: [t('Calculer à la main', 'Work it out by hand'), t('Un cas chiffré, vérifié à la saisie', 'A worked case, checked as you type'), 'edit-3'],
    exercices: [t('S’exercer', 'Exercises'), t('Du plus simple au type examen', 'From the basics to exam style'), 'target'],
    code: [t('Programmer en Python', 'Code it in Python'), t('L’énoncé, les indices et la solution', 'The task, the hints and the solution'), 'terminal'],
    mots: [t('Vocabulaire anglais', 'French vocabulary'), t('Les termes, en entretien', 'The terms, in an interview'), 'globe'],
  };
};
export const PATH_ICON: Record<PathId, IconName> = { statistique: 'bar-chart-2', probabilites: 'pie-chart', mathematiques: 'divide-circle', actuariat: 'shield', excel: 'grid' };
export const pathName = (id: PathId, lang: 'fr' | 'en') => catalogue().parcours.find((p) => p.id === id)?.titre[lang] ?? '';

export function SessionRow({ x, now }: { x: SessionInfo; now?: boolean }) {
  const c = useTheme(), t = useT(), s = useStore((v) => v), done = isDone(s, x), n = doneParts(s, x), all = needed(x).length;
  return (
    <Card onPress={() => router.push({ pathname: '/session/[id]', params: { id: x.id } })} style={now ? { borderColor: c.gold, borderWidth: 2 } : undefined}>
      <Row gap={14}>
        <Ring size={46} value={n / all} color={done ? c.good : c.gold}><Icon name={done ? 'check' : 'play'} size={17} color={done ? c.good : c.ink} /></Ring>
        <View style={{ flex: 1 }}><T look="strong" color="ink">{x.titre[s.lang]}</T><T look="small">{done ? t('Terminée', 'Finished') : n ? t(`${n} parties sur ${all}`, `${n} parts out of ${all}`) : t(`${x.minutes} minutes environ`, `About ${x.minutes} minutes`)}</T></View>
        <Icon name="chevron-right" color={c.muted} />
      </Row>
    </Card>
  );
}
export function VideoRow({ v, label }: { v: Video; label?: string }) {
  const c = useTheme(), t = useT();
  return (
    <Pressable accessibilityRole="button" accessibilityLabel={`${t('Vidéo', 'Video')}. ${v.titre}`} onPress={() => router.push({ pathname: '/video/[id]', params: { id: v.id } })} style={({ pressed }) => ({ flexDirection: 'row', alignItems: 'center', gap: 14, opacity: pressed ? 0.7 : 1 })}>
      <View><Image source={{ uri: poster(v.id) }} style={{ width: 136, height: 77, borderRadius: 12, backgroundColor: NIGHT.bg }} accessible={false} /><View style={{ position: 'absolute', right: 6, bottom: 6, width: 26, height: 26, borderRadius: 13, backgroundColor: '#000000AA', alignItems: 'center', justifyContent: 'center' }}><Icon name="play" size={13} color="#FFFFFF" /></View></View>
      <View style={{ flex: 1 }}>{label ? <T look="label">{label}</T> : null}<T look="strong" color="ink" numberOfLines={3}>{v.titre}</T></View>
    </Pressable>
  );
}
export function SheetRow({ id }: { id: string }) {
  const lang = useStore((s) => s.lang), f = catalogue().fiches[id];
  if (!f) return null;
  return <Card tone="main" onPress={() => router.push({ pathname: '/sheet/[id]', params: { id } })}><Row gap={14}><Icon name="file-text" color={NIGHT.gold} /><View style={{ flex: 1 }}><T look="label" color={NIGHT.soft}>{f.etiquette[lang]}</T><T look="strong" color={NIGHT.text}>{f.titre[lang]}</T></View><Icon name="chevron-right" color={NIGHT.soft} /></Row></Card>;
}
