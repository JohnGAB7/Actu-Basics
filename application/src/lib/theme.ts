// Colours of the site (labs/site/assets/style.css): night blue, data blue and gold, in light and in dark.
import { useColorScheme } from 'react-native';
import { useStore } from './store';

const light = {
  dark: false, bg: '#F8F7F3', card: '#FFFFFF', soft: '#ECEAE3', line: '#E3E1DA', ink: '#0B1B33', text: '#26303B', muted: '#5E6B78',
  main: '#0B1B33', onMain: '#F8F7F3', blue: '#1273B8', blueFill: '#1685D5', blueSoft: '#E4F0FA', gold: '#E0A526', goldInk: '#7A5310', goldSoft: '#F8EFDB',
  good: '#1E7A45', goodSoft: '#E1F2E7', bad: '#B42318', badSoft: '#FBE5E2', code: '#0B1626', codeText: '#DCE6F0',
};
const dark: typeof light = {
  dark: true, bg: '#07111F', card: '#0D1B2E', soft: '#16283F', line: '#1E3048', ink: '#EEF2F7', text: '#D3DCE6', muted: '#93A3B5',
  main: '#F2C14E', onMain: '#0B1B33', blue: '#5AB0EE', blueFill: '#3D9BE0', blueSoft: '#10253D', gold: '#F2C14E', goldInk: '#F2C14E', goldSoft: '#2C2410',
  good: '#6FCF97', goodSoft: '#10291B', bad: '#F59E92', badSoft: '#331513', code: '#040B15', codeText: '#DCE6F0',
};
export type Theme = typeof light;
export function useTheme(): Theme {
  const phone = useColorScheme(), choice = useStore((s) => s.theme);
  return (choice === 'auto' ? phone : choice) === 'dark' ? dark : light;
}
export const SERIF = 'SourceSerif4_600SemiBold';
export const SANS = 'Inter_400Regular';
export const SEMI = 'Inter_600SemiBold';
export const MONO = 'JetBrainsMono_400Regular';
/** Night blue of the brand: main cards, same in light and in dark. */
export const NIGHT = { bg: '#0A1F3D', box: '#14315A', text: '#FFFFFF', soft: '#B9C8DB', gold: '#F5BE3D', blue: '#4DB5FF' };
