import { router } from 'expo-router';
import { Points } from '../components/Rich';
import { Card, Head, Screen, T } from '../components/ui';
import { useT } from '../lib/i18n';
export default function Privacy() {
  const t = useT();
  return (
    <Screen>
      <Head title={t('Confidentialité', 'Privacy')} onBack={() => router.back()} /><T look="big">{t('Tes données restent sur ton téléphone', 'Your data stays on your phone')}</T>
      <Card><T look="head">{t('Ce qui est enregistré', 'What is saved')}</T><Points icon="check" items={[t('Ta progression, tes réponses manquées et tes révisions.', 'Your progress, your missed answers and your reviews.'), t('Tes réglages et l’heure de ton rappel.', 'Your settings and the time of your reminder.')]} /><T look="small">{t('Il n’y a pas de compte. Si tu désinstalles l’application, ces données s’effacent.', 'There is no account. If you uninstall the app, this data is erased.')}</T></Card>
      <Card><T look="head">{t('Ce qu’il n’y a pas', 'What there is not')}</T><T>{t('Nous n’ajoutons ni publicité, ni pistage, ni mesure d’utilisation. YouTube peut montrer ses publicités dans une vidéo.', 'We add no advertising, no tracking and no usage statistics. YouTube may show its own advertising in a video.')}</T></Card>
      <Card><T look="head">{t('Les vidéos', 'Videos')}</T><T>{t('Elles passent par YouTube. Quand tu vois une vidéo ou son image, YouTube (Google) reçoit ton adresse IP et applique ses propres règles de confidentialité.', 'They are played by YouTube. When you see a video or its picture, YouTube (Google) receives your IP address and applies its own privacy rules.')}</T></Card>
      <Card><T look="head">{t('Les mises à jour', 'Updates')}</T><T>{t('Les corrections et les PDF viennent du site Actu-Basics, chez Cloudflare, qui reçoit alors ton adresse IP.', 'Corrections and PDFs come from the Actu-Basics site, hosted by Cloudflare, which then receives your IP address.')}</T></Card>
    </Screen>
  );
}
