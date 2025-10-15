#!/bin/bash
kill -9 `ps -ef|grep run_emb7_my|grep -v grep|cut -c 9-16`