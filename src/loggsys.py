#!/usr/bin/env python
# -*- coding: utf-8 -*-
#
# Copyright (C) 2025 Christian Ther
# 
#  Redistribution and use in source and binary forms, with or without
#  modification, are permitted provided that the following conditions are met:
#  
#  1. Redistributions of source code must retain the above copyright notice,
#     this list of conditions and the following disclaimer.
#  
#  2. Redistributions in binary form must reproduce the above copyright notice,
#     this list of conditions and the following disclaimer in the documentation
#     and/or other materials provided with the distribution.
#  
#  THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS" AND
#  ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED
#  WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
#  DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT OWNER OR CONTRIBUTORS BE LIABLE FOSR
#  ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES
#  (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES;
#  LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND
#  ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT
#  (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS
#  SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.

import logging


# use WARNING as the default log level
logging.basicConfig(format="{asctime} - {levelname:<10} - {message}", style="{", datefmt="%Y-%m-%d %H:%M:%S", level=logging.WARNING)
logging.addLevelName(logging.CRITICAL, 'ERROR')
logging.addLevelName(logging.ERROR, 'WARNING')
logging.addLevelName(logging.WARNING, 'INFO')
logging.addLevelName(logging.INFO, 'DEBUG')

log = logging.getLogger()

def log_conf_srv(path):
    logging.basicConfig(filename=path, filemode='a', format="{asctime} - {levelname:<10} - {message}", style="{", datefmt="%Y-%m-%d %H:%M:%S", level=logging.WARNING, force=True)
    
def log_conf_level(level_name):
    level = getattr(logging, level_name, logging.WARNING)
    logging.getLogger().setLevel(level)
