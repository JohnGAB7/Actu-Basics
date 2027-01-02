import { router, useLocalSearchParams } from 'expo-router';
import { useEffect } from 'react';
import { View } from 'react-native';
import { usePartNames, VideoRow } from '../../components/parts';
import { Points, Rich, WithFormulas } from '../../components/Rich';
import { Button, Card, Head, Icon, Ring, Row, Screen, T } from '../../components/ui';
import { doneParts, isDone, isOut, needed, placeOf, session, useCatalogue, videoAt } from '../../lib/content';
import { useT } from '../../lib/i18n';
import { PartId, set, useStore } from '../../lib/store';
import { useTheme } from '../../lib/theme';
import { Around } from '../module/[id]';

export default function SessionHome() {
  const { id } = useLocalSearchParams<{ id: string }>(), t = useT(), c = useTheme(), s = useStore((x) => x), names = usePartNames(); useCatalogue();
  const at = placeOf(id), x = session(s.lang, id);
  useEffect(() => { if (at) set({ last: id, path: at.path.id }); }, [id]);
  if (!at || !x) return <Screen><Head onBack={() => router.back()} /><T>{t('Cette séance n’existe pas.', 'This session does not exist.')}</T></Screen>;
  const { info, module } = at, parts = s.parts[id] ?? {}, todo = needed(info).find((p) => !parts[p]), alone = module.seances.length === 1;
  const mine = info.videos.map(videoAt).map((v) => v?.video).filter((v) => !!v && v.langue === s.lang && isOut(v));
  const open = (part: PartId) => router.push({ pathname: '/session/play', params: { id, part } });
  return (
    <WithFormulas list={x.F}>
      <Screen footer={<Button title={!todo ? t('Refaire les questions', 'Do the questions again') : doneParts(s, info) ? t('Continuer', 'Continue') : t('Commencer', 'Start')} onPress={() => open(todo ?? 'verifie')} />}>
        <Head title={`${at.path.titre[s.lang]} · ${module.code}`} onBack={() => router.back()} right={isDone(s, info) ? <Icon name="check-circle" color={c.good} /> : null} />
        <T look="big">{x.titre}</T>{x.accroche ? <Rich x={x.accroche} /> : null}
        {mine.length ? <Card style={{ gap: 12 }}><T look="label">{t('La vidéo de la séance', 'The video of the session')}</T>{mine.map((v) => <VideoRow key={v!.id} v={v!} />)}</Card> : null}
        <View style={{ gap: 10 }}>{info.parties.map((p) => {
          const r = parts[p];
          return (
            <Card key={p} onPress={() => open(p)} style={p === todo ? { borderColor: c.gold, borderWidth: 2 } : undefined}>
              <Row gap={14}>
                <Ring size={48} value={r ? (r.n ? r.ok / r.n : 1) : 0} color={c.good}><Icon name={r ? 'check' : names[p][2]} size={19} color={r ? c.good : c.ink} /></Ring>
                <View style={{ flex: 1 }}><T look="strong" color="ink">{names[p][0]}</T><T look="small">{r?.n ? t(`${r.ok} sur ${r.n}`, `${r.ok} out of ${r.n}`) : names[p][1]}</T></View><Icon name="chevron-right" color={c.muted} />
              </Row>
            </Card>);
        })}</View>
        {x.cours ? <>
          <Card tone="soft" onPress={() => router.push({ pathname: '/session/course', params: { id } })}><Row gap={14}><Icon name="book" color={c.blue} /><View style={{ flex: 1 }}><T look="strong" color="ink">{t('Le cours complet', 'The full course')}</T><T look="small">{t('Définitions, méthodes, exemples et aide-mémoire', 'Definitions, methods, examples and key facts')}</T></View><Icon name="chevron-right" color={c.muted} /></Row></Card>
        </> : null}
        {alone ? <Around m={module} videos={info.videos} /> : null}
        {x.cours ? <><T look="label" style={{ marginTop: 6 }}>{t('À la fin, tu sauras', 'By the end, you can')}</T><Points items={x.cours.vue.objectifs} icon="check" /></> : null}
      </Screen>
    </WithFormulas>
  );
}
