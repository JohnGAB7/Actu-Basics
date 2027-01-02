// The PDF of a summary sheet: downloaded once from the site, then kept on the phone.
import { Directory, File, Paths } from 'expo-file-system';
import * as Sharing from 'expo-sharing';

export async function sharePdf(url: string, title: string) {
  const name = decodeURIComponent(url.split('/').pop()!), folder = new Directory(Paths.document, 'fiches');
  if (!folder.exists) folder.create({ intermediates: true });
  const file = new File(folder, name);
  if (!file.exists) { const half = new File(folder, `${name}.part`); if (half.exists) half.delete(); await File.downloadFileAsync(url, half); await half.move(file); }
  await Sharing.shareAsync(new File(folder, name).uri, { mimeType: 'application/pdf', dialogTitle: title });
}
