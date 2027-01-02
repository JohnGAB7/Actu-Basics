import { useState } from 'react';
import { FlatList, ScrollView, View } from 'react-native';
import { useSafeAreaInsets } from 'react-native-safe-area-context';
import { PATH_ICON, VideoRow } from '../../components/parts';
import { Pill, Row, T, UnderStatusBar } from '../../components/ui';
import { isOut, useCatalogue } from '../../lib/content';
import { useT } from '../../lib/i18n';
import { Lang, PathId, useStore } from '../../lib/store';

export default function Videos() {
  const t = useT(), inset = useSafeAreaInsets(), own = useStore((s) => s.lang), cat = useCatalogue(), [spoken, setSpoken] = useState<Lang>(own), [path, setPath] = useState<PathId | null>(null);
  const all = cat.parcours.flatMap((p) => p.domaines.flatMap((d) => d.modules.flatMap((m) => m.videos.map((v) => ({ v, p }))))).filter(({ v }) => v.langue === spoken && isOut(v));
  const list = all.filter(({ p }) => !path || p.id === path).sort((a, b) => b.v.sortie.localeCompare(a.v.sortie));
  return (<>
    <FlatList data={list} keyExtractor={({ v }) => v.id} initialNumToRender={8} contentContainerStyle={{ padding: 20, paddingTop: inset.top + 16, gap: 16, width: '100%', maxWidth: 640, alignSelf: 'center' }}
      ListHeaderComponent={<View style={{ gap: 14, marginBottom: 4 }}>
        <T look="big">{t('Vidéos', 'Videos')}</T>
        <Row gap={8}><Pill title={t('En français', 'In French')} on={spoken === 'fr'} onPress={() => setSpoken('fr')} /><Pill title={t('En anglais', 'In English')} on={spoken === 'en'} onPress={() => setSpoken('en')} /></Row>
        <ScrollView horizontal showsHorizontalScrollIndicator={false} contentContainerStyle={{ gap: 8 }}><Pill title={t('Tout', 'All')} on={!path} onPress={() => setPath(null)} />{cat.parcours.filter((p) => all.some((x) => x.p.id === p.id)).map((p) => <Pill key={p.id} icon={PATH_ICON[p.id]} title={p.titre[own].replace(/^Parcours | path$/g, '').replace(/^./, (x) => x.toUpperCase())} on={path === p.id} onPress={() => setPath(p.id)} />)}</ScrollView>
        <T look="small">{t('Avec une connexion. Les plus récentes d’abord.', 'With a connection. Latest first.')}</T>
      </View>}
      renderItem={({ item: { v, p } }) => <VideoRow v={v} label={p.titre[own]} />} />
    <UnderStatusBar /></>
  );
}
