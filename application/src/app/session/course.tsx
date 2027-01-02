import { router, useLocalSearchParams } from 'expo-router';
import { ReactNode, useState } from 'react';
import { Linking, Pressable, View } from 'react-native';
import { CodeBox, Display, Inset, Points, Rich, WithFormulas } from '../../components/Rich';
import { Card, Head, Icon, Pill, Row, Screen, T } from '../../components/ui';
import { Code, Course as C, Rich as R, session } from '../../lib/content';
import { useT } from '../../lib/i18n';
import { useStore } from '../../lib/store';
import { useTheme } from '../../lib/theme';

type Tab = 'course' | 'methods' | 'examples' | 'facts';
const isCode = (x: unknown): x is Code => typeof x === 'object' && x !== null && 'code' in x;
function Procedure({ x }: { x: C['applications'][number]['procedure'][number] }) {
  if (isCode(x)) return <CodeBox text={x.code} />;
  if (typeof x === 'object' && 'm' in x) return <>{x.m.map((y, i) => (isCode(y) ? <CodeBox key={i} text={y.code} /> : <Rich key={i} x={y} />))}</>;
  return <Rich x={x} />;
}
/** A card that opens, so that a long page stays short. */
function Fold({ title, open, children }: { title: R; open?: boolean; children: ReactNode }) {
  const c = useTheme(), [on, setOn] = useState(!!open);
  return (
    <Card style={{ gap: 14 }}>
      <Pressable accessibilityRole="button" accessibilityState={{ expanded: on }} onPress={() => setOn(!on)} style={{ flexDirection: 'row', alignItems: 'center', gap: 10 }}><Inset by={70}><Rich x={title} look="strong" style={{ flex: 1 }} /></Inset><Icon name={on ? 'chevron-up' : 'chevron-down'} color={c.muted} /></Pressable>
      {on ? <Inset by={38}>{children}</Inset> : null}
    </Card>
  );
}
export default function Course() {
  const { id } = useLocalSearchParams<{ id: string }>(), t = useT(), lang = useStore((s) => s.lang), x = session(lang, id), [tab, setTab] = useState<Tab>('course'), k = x?.cours;
  if (!x || !k) return <Screen><Head onBack={() => router.back()} /><T>{t('Ce cours n’existe pas.', 'This course does not exist.')}</T></Screen>;
  const label = (s: string) => <T look="label">{s}</T>;
  const tabs: [Tab, string][] = [['course', t('Cours', 'Course')], ['methods', t('Méthodes', 'Methods')], ['examples', t('Exemples', 'Examples')], ['facts', t('L’essentiel', 'Key facts')]];
  return (
    <WithFormulas list={x.F}>
      <Screen>
        <Head title={t('Le cours complet', 'The full course')} onBack={() => router.back()} /><T look="big">{x.titre}</T>
        <Row gap={8} style={{ flexWrap: 'wrap' }}>{tabs.map(([v, name]) => <Pill key={v} title={name} on={tab === v} onPress={() => setTab(v)} />)}</Row>
        {tab === 'course' ? <>
          <Rich x={k.vue.question} look="question" /><Rich x={k.vue.pourquoi} />
          {k.vue.prerequis.length ? <Fold title={t('Avant de commencer', 'Before you start')}><Points items={k.vue.prerequis} icon="check" /></Fold> : null}
          {k.sections.map((s, i) => <View key={i} style={{ gap: 12, marginTop: 10 }}><Rich x={s.titre} look="question" /><Rich x={s.contenu} />{s.formules?.map((f, j) => <View key={j} style={{ gap: 8 }}><Display x={f.formule} /><Rich x={f.explication} look="small" /></View>)}</View>)}
        </> : tab === 'methods' ? k.methodes.map((m, i) => (
          <Fold key={i} title={m.titre} open={i === 0}>
            <Rich x={m.quand_utiliser} look="small" />{label(t('Étapes', 'Steps'))}<Points items={m.etapes} />
            {m.controles?.length ? <>{label(t('Contrôler', 'Check your work'))}<Points items={m.controles} icon="check" /></> : null}
            {m.erreurs?.length ? <>{label(t('Erreurs fréquentes', 'Common mistakes'))}<Points items={m.erreurs} icon="alert-triangle" /></> : null}
          </Fold>)) : tab === 'examples' ? <>
          {k.exemples.map((e, i) => (
            <Fold key={i} title={e.titre} open={i === 0}>
              <Rich x={e.enonce} />{label(t('Raisonnement', 'Reasoning'))}<Points items={e.raisonnement} />
              {label(t('Résultat', 'Result'))}<Rich x={e.resultat} look="strong" /><Rich x={e.interpretation} />
              {e.controles?.length ? <>{label(t('Contrôle', 'Check'))}<Points items={e.controles} icon="check" /></> : null}
            </Fold>))}
          <T look="title" style={{ marginTop: 10 }}>{t('Applications', 'Applications')}</T>
          {k.applications.map((a, i) => (
            <Fold key={i} title={a.titre}>
              <Rich x={a.contexte} /><Rich x={a.objectif} look="strong" />
              {a.entrees?.length ? <>{label(t('Données', 'Data'))}<Points items={a.entrees} icon="circle" /></> : null}{a.hypotheses?.length ? <>{label(t('Hypothèses', 'Assumptions'))}<Points items={a.hypotheses} icon="circle" /></> : null}
              {label(t('Marche à suivre', 'Procedure'))}{a.procedure.map((p, j) => <Procedure key={j} x={p} />)}
              {a.sorties?.length ? <>{label(t('Ce que tu obtiens', 'What you get'))}<Points items={a.sorties} icon="arrow-right" /></> : null}{a.validation?.length ? <>{label(t('Valider', 'Validate'))}<Points items={a.validation} icon="check" /></> : null}{a.limites?.length ? <>{label(t('Limites', 'Limits'))}<Points items={a.limites} icon="alert-triangle" /></> : null}
            </Fold>))}
        </> : <>
          <Card tone="soft"><Inset by={36}><Points items={k.memo} /></Inset></Card>
          <T look="title">{t('Glossaire', 'Glossary')}</T>{k.glossaire.map((g) => <View key={g.terme_fr + g.terme_en} style={{ gap: 2 }}><T look="strong" color="ink">{lang === 'fr' ? g.terme_fr : g.terme_en}</T><T look="label" color="blue">{lang === 'fr' ? g.terme_en : g.terme_fr}</T><Rich x={g.definition} /></View>)}
          <T look="title">{t('Je sais', 'I can')}</T><Points items={k.maitrise} icon="check-square" />
          {k.references.length ? <><T look="title">{t('Pour aller plus loin', 'Further reading')}</T>{k.references.map((r, i) => <Pressable key={i} disabled={!r.url} accessibilityRole={r.url ? 'link' : undefined} onPress={() => r.url && Linking.openURL(r.url).catch(() => {})}><Rich x={r.titre} color={r.url ? 'blue' : 'ink'} look="strong" />{r.detail ? <Rich x={r.detail} look="small" /> : null}</Pressable>)}</> : null}
        </>}
      </Screen>
    </WithFormulas>
  );
}
