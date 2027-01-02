import { router, useLocalSearchParams } from 'expo-router';
import { useState } from 'react';
import { Linking, useWindowDimensions, View } from 'react-native';
import { SessionRow, SheetRow } from '../../components/parts';
import { Player } from '../../components/Player';
import { Button, Head, Screen, T } from '../../components/ui';
import { channel, isOut, useCatalogue, videoAt } from '../../lib/content';
import { useT } from '../../lib/i18n';
import { useStore } from '../../lib/store';

export default function Video() {
  const { id } = useLocalSearchParams<{ id: string }>(), t = useT(), lang = useStore((s) => s.lang); useCatalogue();
  const at = videoAt(id), width = Math.min(useWindowDimensions().width, 640), [failed, setFailed] = useState(false), [go, setGo] = useState(0);
  if (!at || !isOut(at.video)) return <Screen><Head onBack={() => router.back()} /><T>{t('Cette vidéo n’est pas encore sortie.', 'This video is not out yet.')}</T></Screen>;
  const { video: v, module: m, path } = at, own = m.seances.filter((x) => x.videos.includes(id)), sessions = own.length ? own : m.seances;
  const open = (url: string) => Linking.openURL(url).catch(() => {});
  return (
    <Screen>
      <Head title={`${path.titre[lang]} · ${m.code}`} onBack={() => router.back()} />
      <View style={{ marginHorizontal: -20, width, height: Math.round(width * 9 / 16), backgroundColor: '#000' }}>
        {failed ? <View style={{ flex: 1, alignItems: 'center', justifyContent: 'center', padding: 20, gap: 8 }}><T center color="#FFFFFF">{t('La vidéo demande une connexion.', 'The video needs a connection.')}</T><Button kind="gold" title={t('Réessayer', 'Try again')} onPress={() => { setFailed(false); setGo(go + 1); }} /></View>
          : <Player key={go} video={id} lang={lang} onFail={() => setFailed(true)} />}
      </View>
      <T look="title">{v.titre}</T>
      <Button kind="gold" icon="bell" title={t('S’abonner à la chaîne', 'Subscribe to the channel')} onPress={() => open(`https://www.youtube.com/@${channel(path.id, v.langue)}?sub_confirmation=1`)} />
      <Button kind="line" icon="external-link" title={t('Voir sur YouTube', 'Watch on YouTube')} onPress={() => open(`https://www.youtube.com/watch?v=${id}`)} />
      {sessions.length || m.fiches.length ? <T look="label" style={{ marginTop: 6 }}>{t('Pour t’entraîner', 'To practise')}</T> : null}
      {sessions.map((x) => <SessionRow key={x.id} x={x} />)}{m.fiches.length === 1 ? <SheetRow id={m.fiches[0]} /> : null}
    </Screen>
  );
}
