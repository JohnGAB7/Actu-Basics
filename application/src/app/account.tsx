import { router } from 'expo-router';
import { useState } from 'react';
import { Button, Card, Head, Row, Screen, T } from '../components/ui';
import { deleteAccount, signOut, sync } from '../lib/account';
import { useT } from '../lib/i18n';
import { useStore } from '../lib/store';

export default function Account() {
  const t = useT(), user = useStore((s) => s.user), [busy, setBusy] = useState(false), [note, setNote] = useState(''), [sure, setSure] = useState(false);
  const run = async (f: () => Promise<boolean>, no: string, yes = '') => { setBusy(true); setNote(''); const ok = await f().catch(() => false); setBusy(false); setNote(ok ? yes : no); };
  return (
    <Screen>
      <Head title={t('Mon compte', 'My account')} onBack={() => router.back()} />
      <T look="big">{t('Tu es connecté·e', 'You are signed in')}</T><T>{user?.email}</T>
      <Button icon="refresh-cw" kind="line" busy={busy && !sure} title={t('Synchroniser', 'Sync')} onPress={() => run(sync, t('La synchronisation a échoué. Ta progression reste sur ce téléphone.', 'Sync failed. Your progress stays on this phone.'), t('Tes séances terminées sont enregistrées sur ton compte.', 'Your finished sessions are saved to your account.'))} />
      <Button kind="line" icon="log-out" disabled={busy} title={t('Se déconnecter', 'Sign out')} onPress={() => signOut()} />
      {sure ? <Card tone="gold"><T look="strong">{t('Supprimer ton compte et toute ta progression, ici et sur le site ? C’est définitif.', 'Delete your account and all your progress, here and on the site? This is permanent.')}</T><Row><Button style={{ flex: 1 }} kind="line" busy={busy} title={t('Supprimer', 'Delete')} onPress={() => run(deleteAccount, t('Le compte n’a pas pu être supprimé. Vérifie ta connexion, puis réessaie.', 'The account could not be deleted. Check your connection, then try again.'))} /><Button style={{ flex: 1 }} title={t('Garder', 'Keep')} onPress={() => setSure(false)} /></Row></Card>
        : <Button kind="plain" icon="trash-2" title={t('Supprimer mon compte', 'Delete my account')} onPress={() => setSure(true)} />}
      {note ? <T accessibilityLiveRegion="polite">{note}</T> : null}
    </Screen>
  );
}
