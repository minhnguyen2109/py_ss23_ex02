def calculate_disk_blocks(size_bytes, block_size=4096):
    so_nguyen = size_bytes // block_size
    phat_sinh_du = size_bytes % block_size
    
    if phat_sinh_du > 0:
        return so_nguyen + 1
    else:
        return so_nguyen
