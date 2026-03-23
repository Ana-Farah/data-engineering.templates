#!/bin/bash

src_remote="gdrive_svc"
dest_remote="s3_landing"
dest_subdir="datalake-neon-landing-prod/workspace/"

for dir in $(rclone lsf $src_remote: --dirs-only); do
    for file in $(rclone lsf $src_remote:$dir/ --files-only); do
        rclone move $src_remote:$dir$file $dest_remote:$dest_subdir$dir --no-traverse --transfers=100 --checkers=100
    done
done