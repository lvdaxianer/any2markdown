import os
from concurrent.futures import ThreadPoolExecutor , as_completed
from loguru import logger
import threading


def do_multi_thread_run_task ( total_tasks: int, loop_callback: callable, max_workers = 1, **kwargs) :
    """
    多线程执行任务

    eg:
    **keyword
    {"title": "xx", "description": "yy"}

    :param total_tasks: 总的任务数
    :param max_workers: 线程个数
    :param loop_callback 遍历的方法回调
    :param kwargs: 其他的结果集合
    """

    # worker 数字转换
    logger.info(f"before max_workers: {max_workers}")

    try:
        max_workers = int(max_workers)
    except Exception as e:
        logger.error(e)
        max_workers = 1

    if kwargs.get("title"):
        logger.debug(kwargs.get("title"))
    if kwargs.get("description"):
        logger.debug(kwargs.get("description"))

    ## 最大的任务数 只能在[1, cpu_count + 1]
    if max_workers <= 0 or max_workers >= os.cpu_count() + 2:
        max_workers = os.cpu_count() + 1

    logger.info(f"after max_workers: {max_workers}")

    ## 创建线程池
    with ThreadPoolExecutor ( max_workers = max_workers ) as executor :
        # 提交所有任务到线程池
        futures = { }

        for task_squeue in range ( 1 , total_tasks + 1 ) :
            # 提交任务并关联任务ID
            future = executor.submit ( loop_callback , task_squeue )
            futures [ future ] = task_squeue

        ## 按完成顺序处理结果
        success_count = 0
        tail_count = 0

        for future in as_completed ( futures ) :
            task_squeue = futures [ future ]
            try:
                future.result()
                success_count += 1
            except Exception as e:
                tail_count += 1
                logger.error(f"{threading.get_ident()}: 任务 {task_squeue} 执行失败: {e}")
            finally:
                logger.debug(f"{threading.get_ident()} 进度: success/total:{success_count}/{total_tasks} fail/total:{tail_count}/{total_tasks}")

# 模拟任务函数
def task ( task_id ) :
    import time
    import random
    import threading

    """模拟执行任务，随机耗时0.5-2秒"""
    duration = random.uniform ( 0.5 , 2.0 )
    print ( f"任务 {task_id} 开始执行，预计耗时 {duration:.2f} 秒" )
    print ( f"执行线程id是: {threading.get_ident()}" )
    time.sleep ( duration )
    result = f"任务 {task_id} 完成（耗时 {duration:.2f} 秒）"
    return result


if __name__ == "__main__" :
    do_multi_thread_run_task(
        total_tasks=2,
        max_workers=1,
        loop_callback=task
    )