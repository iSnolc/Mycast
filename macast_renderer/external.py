# Copyright (c) 2021 by xfangfang. All Rights Reserved.

import logging
import os
import shutil
import subprocess
import sys
import threading

import cherrypy

from macast.renderer import Renderer
from macast.utils import Setting, SettingProperty

logger = logging.getLogger("ExternalPlayerRenderer")


class ExternalPlayerRenderer(Renderer):
    """通过播放器命令行打开投屏媒体的基础 renderer。"""

    player_name = "External Player"
    setting_property = None
    executable_names = ()

    def __init__(self, lang=None):
        if lang is None:
            super(ExternalPlayerRenderer, self).__init__()
        else:
            super(ExternalPlayerRenderer, self).__init__(lang)
        self.process = None
        self.process_lock = threading.Lock()

    def find_executable(self):
        """按配置、PATH 和常见安装目录查找播放器。"""
        configured_path = Setting.get(self.setting_property, "")
        if configured_path:
            configured_path = os.path.expandvars(os.path.expanduser(str(configured_path)))
            if os.path.isfile(configured_path):
                return os.path.abspath(configured_path)
            executable = shutil.which(configured_path)
            if executable:
                return executable
            raise FileNotFoundError(
                "找不到{}可执行文件：{}。请在高级设置中配置 {}。".format(
                    self.player_name, configured_path, self.setting_property.name))

        for executable_name in self.executable_names:
            executable = shutil.which(executable_name)
            if executable:
                return executable

        for candidate in self.default_paths():
            if os.path.isfile(candidate):
                return candidate

        raise FileNotFoundError(
            "找不到{}。请将其加入 PATH，或在高级设置中配置 {}。".format(
                self.player_name, self.setting_property.name))

    def default_paths(self):
        return []

    def build_command(self, executable, url):
        """生成播放器命令；URL 作为独立参数传入，避免命令注入。"""
        return [executable, url]

    def set_media_pause(self):
        # 外部播放器暂无统一控制接口，无法转发 Macast 的 DLNA 控制命令。
        pass

    def set_media_resume(self):
        pass

    def set_media_volume(self, data):
        pass

    def set_media_mute(self, data):
        pass

    def set_media_position(self, data):
        pass

    def _terminate_process(self):
        with self.process_lock:
            process = self.process
            self.process = None
            if process is None or process.poll() is not None:
                return
            try:
                process.terminate()
                process.wait(timeout=2)
            except Exception:
                try:
                    process.kill()
                except Exception as error:
                    logger.warning("停止 %s 失败：%s", self.player_name, error)

    def set_media_url(self, url, start="0"):
        """停止上一个实例并用外部播放器打开新的投屏 URL。"""
        self._terminate_process()
        try:
            executable = self.find_executable()
            command = self.build_command(executable, url)
            process = subprocess.Popen(
                command,
                stdin=subprocess.DEVNULL,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                env=Setting.get_system_env())
            with self.process_lock:
                self.process = process
            logger.info("启动 %s：%s", self.player_name, command)
            cherrypy.engine.publish("renderer_av_uri", url)
        except Exception as error:
            logger.error("启动 %s 失败：%s", self.player_name, error)
            self.set_state_transport_error()
            cherrypy.engine.publish("app_notify", self.player_name, str(error))

    def set_media_stop(self):
        self._terminate_process()
        cherrypy.engine.publish("renderer_av_stop")

    def stop(self):
        self._terminate_process()
        super(ExternalPlayerRenderer, self).stop()


class VLCRenderer(ExternalPlayerRenderer):
    player_name = "VLC"
    setting_property = SettingProperty.VLCPath

    def __init__(self, lang=None):
        self.executable_names = ("vlc.exe", "vlc") if os.name == "nt" else ("vlc",)
        super(VLCRenderer, self).__init__(lang)

    def default_paths(self):
        if os.name == "nt":
            paths = []
            for program_files in (os.environ.get("ProgramW6432"),
                                  os.environ.get("ProgramFiles"),
                                  os.environ.get("ProgramFiles(x86)")):
                if program_files:
                    paths.append(os.path.join(program_files, "VideoLAN", "VLC", "vlc.exe"))
            return paths
        if sys.platform == "darwin":
            return ["/Applications/VLC.app/Contents/MacOS/VLC"]
        return []

    def build_command(self, executable, url):
        # 禁止复用已有实例，确保每次投屏都能打开当前 URL。
        return [executable, "--no-one-instance", url]


class PotPlayerRenderer(ExternalPlayerRenderer):
    player_name = "PotPlayer"
    setting_property = SettingProperty.PotPlayerPath
    executable_names = ("PotPlayerMini64.exe", "PotPlayerMini.exe", "PotPlayer.exe")

    def default_paths(self):
        if os.name != "nt":
            return []
        paths = []
        for program_files in (os.environ.get("ProgramW6432"),
                              os.environ.get("ProgramFiles"),
                              os.environ.get("ProgramFiles(x86)")):
            if program_files:
                paths.extend([
                    os.path.join(program_files, "DAUM", "PotPlayer", "PotPlayerMini64.exe"),
                    os.path.join(program_files, "DAUM", "PotPlayer", "PotPlayerMini.exe"),
                    os.path.join(program_files, "DAUM", "PotPlayer", "PotPlayer.exe"),
                ])
        local_app_data = os.environ.get("LOCALAPPDATA")
        if local_app_data:
            paths.extend([
                os.path.join(local_app_data, "Programs", "PotPlayer", "PotPlayerMini64.exe"),
                os.path.join(local_app_data, "Programs", "PotPlayer", "PotPlayerMini.exe"),
            ])
        return paths


__all__ = ["VLCRenderer", "PotPlayerRenderer"]
