#!/bin/bash
kill -9 `ps -ef|grep run_emb7_yzb|grep -v grep|cut -c 9-16`