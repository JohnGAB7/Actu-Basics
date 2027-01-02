import { useEffect, useState } from 'react';
import { BackHandler, KeyboardAvoidingView, TextInput } from 'react-native';
import { Points } from '../components/Rich';
import { Button, Screen, T } from '../components/ui';
import { enterCode, sendCode } from '../lib/account';
import { useT } from '../lib/i18n';
import { SANS, useTheme } from '../lib/theme';
import Privacy from './privacy';
import { Logo } from './welcome';

export default function SignIn() {
  const t = useT(), c = useTheme(), [email, setEmail] = useState(''), [code, setCode] = useState(''), [sent, setSent] = useState(''), [busy, setBusy] = useState(false), [note, setNote] = useState(''), [bad, setBad] = useState(false), [why, setWhy] = useState(false);
  useEffect(() => { const sub = BackHandler.addEventListener('hardwareBackPress', () => { if (!why) return false; setWhy(false); return true; }); return () => sub.remove(); }, [why]);
  const field = { fontFamily: SANS, fontSize: 18, color: c.ink, backgroundColor: c.card, borderWidth: 2, borderColor: c.line, borderRadius: 16, paddingHorizontal: 16, height: 58 };
  const run = async (f: () => Promise<boolean>, no: string, yes = '') => { setBusy(true); setNote(''); const ok = await f().catch(() => false); setBusy(false); setBad(!ok); setNote(ok ? yes : no); return ok; };
  const ask = async () => { const to = email.trim().toLowerCase(); if (await run(() => sendCode(to), t('Le code n’a pas pu être envoyé. Vérifie l’adresse et ta connexion, puis réessaie dans quelques minutes.', 'The code could not be sent. Check the address and your connection, then try again in a few minutes.'))) { setSent(to); setCode(''); } };
  if (why) return <Privacy close={() => setWhy(false)} />;
  const typed = /^\S+@\S+\.\S+$/.test(email.trim()), full = code.replace(/\D/g, '').length >= 6;
  const enter = () => run(() => enterCode(sent, code), t('Ce code est faux ou trop ancien, ou la connexion manque.', 'This code is wrong or too old, or there is no connection.'));
  return (
    <KeyboardAvoidingView behavior="padding" style={{ flex: 1, backgroundColor: c.bg }}><Screen>
      <Logo size={130} />
      {sent ? <>
        <T look="big" center>{t('Tape ton code', 'Type your code')}</T>
        <T center>{t(`Un code est parti vers ${sent}. Regarde aussi dans les indésirables.`, `A code is on its way to ${sent}. Check your spam folder too.`)}</T>
        <TextInput style={[field, { letterSpacing: 6, textAlign: 'center' }]} value={code} onChangeText={setCode} onSubmitEditing={() => { if (full && !busy) enter(); }} autoFocus inputMode="numeric" autoComplete="one-time-code" maxLength={10} placeholder="000000" placeholderTextColor={c.muted} accessibilityLabel={t('Le code reçu', 'The code you received')} />
        <Button busy={busy} disabled={!full} title={t('Me connecter', 'Sign in')} onPress={enter} />
        <Button kind="line" disabled={busy} title={t('Renvoyer un code', 'Send another code')} onPress={ask} />
        <Button kind="plain" title={t('Changer d’adresse', 'Use another address')} onPress={() => { setSent(''); setNote(''); }} />
      </> : <>
        <T look="big" center>{t('Crée ton compte ou connecte-toi', 'Create your account or sign in')}</T>
        <Points icon="check" items={[t('C’est gratuit, et le même compte sert sur le site.', 'It is free, and the same account works on the site.'), t('Tes séances terminées te suivent d’un appareil à l’autre.', 'Your finished sessions follow you from one device to another.'), t('Pas de mot de passe : tu reçois un code par e-mail.', 'No password: you receive a code by email.')]} />
        <TextInput style={field} value={email} onChangeText={setEmail} onSubmitEditing={() => { if (typed && !busy) ask(); }} editable={!busy} autoCapitalize="none" autoCorrect={false} autoComplete="email" inputMode="email" placeholder={t('Ton adresse e-mail', 'Your email address')} placeholderTextColor={c.muted} accessibilityLabel={t('Ton adresse e-mail', 'Your email address')} />
        <Button busy={busy} disabled={!typed} title={t('Recevoir un code', 'Get a code')} onPress={ask} />
      </>}
      {note ? <T accessibilityLiveRegion="polite" color={bad ? 'bad' : undefined}>{note}</T> : null}
      <Button kind="plain" title={t('Ce que nous gardons, et pourquoi', 'What we keep, and why')} onPress={() => setWhy(true)} />
    </Screen></KeyboardAvoidingView>
  );
}
