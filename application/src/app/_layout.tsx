import { Inter_400Regular, Inter_400Regular_Italic, Inter_600SemiBold } from '@expo-google-fonts/inter';
import { JetBrainsMono_400Regular } from '@expo-google-fonts/jetbrains-mono';
import { SourceSerif4_400Regular, SourceSerif4_400Regular_Italic, SourceSerif4_600SemiBold } from '@expo-google-fonts/source-serif-4';
import { useFonts } from 'expo-font';
import { Stack } from 'expo-router';
import * as SplashScreen from 'expo-splash-screen';
import { StatusBar } from 'expo-status-bar';
import { useEffect } from 'react';
import { AppState } from 'react-native';
import { GestureHandlerRootView } from 'react-native-gesture-handler';
import { sync } from '../lib/account';
import { useStore } from '../lib/store';
import { useTheme } from '../lib/theme';
import { refresh } from '../lib/updates';

SplashScreen.preventAutoHideAsync();

export default function Layout() {
  const c = useTheme(), ready = useStore((s) => s.ready), lang = useStore((s) => s.lang), user = useStore((s) => s.user?.id);
  const [fonts, failed] = useFonts({ Inter_400Regular, Inter_400Regular_Italic, Inter_600SemiBold, SourceSerif4_400Regular, SourceSerif4_400Regular_Italic, SourceSerif4_600SemiBold, JetBrainsMono_400Regular });
  useEffect(() => { refresh(); }, [lang]);
  useEffect(() => { if (!user) return; sync(); const sub = AppState.addEventListener('change', () => { sync(); }); return () => sub.remove(); }, [user]);   // at opening, and when leaving or coming back
  useEffect(() => { if (fonts || failed) SplashScreen.hideAsync(); }, [fonts, failed]);
  if (!fonts && !failed) return null;
  const up = { animation: 'slide_from_bottom', gestureEnabled: false } as const;
  return (
    <GestureHandlerRootView style={{ flex: 1, backgroundColor: c.bg }}>
      <StatusBar style={c.dark ? 'light' : 'dark'} />
      <Stack screenOptions={{ headerShown: false, contentStyle: { backgroundColor: c.bg } }}>
        {/* One single screen before the account: with two, the phone may open the wrong one. */}
        <Stack.Protected guard={!ready}><Stack.Screen name="welcome" /></Stack.Protected>
        <Stack.Protected guard={ready && !user}><Stack.Screen name="signin" /></Stack.Protected>
        <Stack.Protected guard={ready && !!user}>
          <Stack.Screen name="(tabs)" />
          <Stack.Screen name="path/[id]" />
          <Stack.Screen name="module/[id]" />
          <Stack.Screen name="session/[id]" />
          <Stack.Screen name="session/play" options={up} />
          <Stack.Screen name="session/course" />
          <Stack.Screen name="sheet/[id]" />
          <Stack.Screen name="video/[id]" />
          <Stack.Screen name="cards" options={up} />
          <Stack.Screen name="errors" options={up} />
          <Stack.Screen name="account" />
          <Stack.Screen name="privacy" />
        </Stack.Protected>
      </Stack>
    </GestureHandlerRootView>
  );
}
