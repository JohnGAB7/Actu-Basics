import { router } from 'expo-router';
import { Points } from '../components/Rich';
import { Card, Head, Screen, T } from '../components/ui';
import { useT } from '../lib/i18n';
export default function Privacy({ close = () => router.back() }: { close?: () => void }) {
  const t = useT();
  return (
    <Screen>
      <Head title={t('Confidentialité', 'Privacy')} onBack={close} /><T look="big">{t('Tes données et ton compte', 'Your data and your account')}</T>
      <Card><T look="head">{t('Ce qui est sur ton compte', 'What is on your account')}</T><Points icon="check" items={[t('Ton adresse e-mail, la date de ton inscription et de ta dernière connexion.', 'Your email address, the date you joined and the date you last signed in.'), t('Les étapes terminées de chaque séance, et le code Python écrit sur le site.', 'The steps finished in each session, and the Python code written on the site.')]} /><T>{t('Actu-Basics voit ces informations. Elles servent à retrouver ta progression d’un appareil à l’autre, et à savoir qui utilise l’application et le site.', 'Actu-Basics can see this information. It is used to bring back your progress on another device, and to know who uses the app and the site.')}</T><T look="small">{t('Elles sont gardées chez Supabase, dans l’Union européenne, jusqu’à la suppression de ton compte : Moi, Mon compte, Supprimer mon compte.', 'It is kept by Supabase, in the European Union, until you delete your account: Me, My account, Delete my account.')}</T></Card>
      <Card><T look="head">{t('Ce qui reste sur ce téléphone', 'What stays on this phone')}</T><Points icon="check" items={[t('Tes exercices faits, tes scores, tes réponses manquées et tes révisions.', 'Your finished exercises, your scores, your missed answers and your reviews.'), t('Tes réglages et l’heure de ton rappel.', 'Your settings and the time of your reminder.')]} /><T look="small">{t('Si tu désinstalles l’application, ces données s’effacent.', 'If you uninstall the app, this data is erased.')}</T></Card>
      <Card><T look="head">{t('Ce qu’il n’y a pas', 'What there is not')}</T><T>{t('Nous n’ajoutons ni publicité ni pistage, et nous ne vendons aucune donnée. YouTube peut montrer ses publicités dans une vidéo.', 'We add no advertising and no tracking, and we sell no data. YouTube may show its own advertising in a video.')}</T></Card>
      <Card><T look="head">{t('Les vidéos', 'Videos')}</T><T>{t('Elles passent par YouTube. Quand tu vois une vidéo ou son image, YouTube (Google) reçoit ton adresse IP et applique ses propres règles de confidentialité.', 'They are played by YouTube. When you see a video or its picture, YouTube (Google) receives your IP address and applies its own privacy rules.')}</T></Card>
      <Card><T look="head">{t('Les mises à jour', 'Updates')}</T><T>{t('Les corrections et les PDF viennent du site Actu-Basics, chez Cloudflare, qui reçoit alors ton adresse IP.', 'Corrections and PDFs come from the Actu-Basics site, hosted by Cloudflare, which then receives your IP address.')}</T></Card>
    </Screen>
  );
}
