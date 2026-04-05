#!/bin/bash

docker build -t minimal .
docker run -it -e ANTHROPIC_API_KEY="$ANTHROPIC_API_KEY" minimal /bin/bash
