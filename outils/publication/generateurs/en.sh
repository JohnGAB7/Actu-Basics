#!/bin/bash
# usage: en.sh <id> <artifact_id>
set -e
id=$1; art=$2; w=/tmp/en1
mkdir -p $w; cd $w
[ -f a-$id.zip ] || gh api repos/JohnGAB7/JG-s-Learning-English/actions/artifacts/$art/zip > a-$id.zip
unzip -o -q a-$id.zip $id.mp4 $id.srt -d x-$id
mkdir -p /tmp/fen/lot
cp x-$id/$id.srt /tmp/fen/lot/en-$id.srt
split -b 90m -d -a 3 x-$id/$id.mp4 /tmp/fen/lot/en-$id.mp4.part
ls -la /tmp/fen/lot | grep $id
sha256sum x-$id/$id.mp4
rm -rf a-$id.zip x-$id
