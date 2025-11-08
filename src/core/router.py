from src.core.cat_command import cat
from src.core.cd_command import cd
from src.core.cp_command import cp
from src.core.ls_command import ls
from src.core.mv_command import mv
from src.core.rm_command import rm
from src.core.tar_command import tar, untar
from src.core.zip_command import unzip, zip_cmd


def router(command, flag, cur_path, dest_path):
    if command=="ls":
        return ls(flag, cur_path)
    if command == "cp":
        return cp(flag, cur_path, dest_path)
    if command == "cd":
        return cd(cur_path)
    if command == "cat":
        return cat(cur_path)
    if command == "mv":
        return mv(cur_path, dest_path)
    if command == "rm":
        return rm(flag, cur_path)
    if command == "zip":
        return zip_cmd(cur_path, dest_path)
    if command == "unzip":
        return unzip(cur_path)
    if command == "tar":
        return tar(cur_path, dest_path)
    if command == "untar":
        return untar(cur_path)
