from concurrent.futures import ThreadPoolExecutor , as_completed
import time
import threading
import random


# 模拟任务函数
def task ( task_id ) :
    """模拟执行任务，随机耗时0.5-2秒"""
    duration = random.uniform ( 0.5 , 2.0 )
    print ( f"任务 {task_id} 开始执行，预计耗时 {duration:.2f} 秒" )
    print ( f"执行线程id是: {threading.get_ident()}" )
    time.sleep ( duration )
    result = f"任务 {task_id} 完成（耗时 {duration:.2f} 秒）"
    return result


def main ( ) :
    total_tasks = 6  # 总任务数
    max_workers = 5  # 最大线程数

    # 创建线程池
    with ThreadPoolExecutor ( max_workers = max_workers ) as executor :
        # 提交所有任务到线程池
        futures = { }
        for task_id in range ( 1 , total_tasks + 1 ) :
            # 提交任务并关联任务ID
            future = executor.submit ( task , task_id )
            futures [ future ] = task_id

        print ( f"\n已提交 {total_tasks} 个任务，线程池最大并发数: {max_workers}" )
        print ( "任务执行顺序取决于完成时间...\n" )

        # 按完成顺序处理结果
        completed_count = 0
        for future in as_completed ( futures ) :
            task_id = futures [ future ]
            try :
                result = future.result ( )
                print ( f"----: {result}" )
                completed_count += 1
                print ( f"进度: {completed_count}/{total_tasks} | 活跃线程数: {executor._work_queue.qsize ( )}" )
            except Exception as e :
                print ( f"任务 {task_id} 执行失败: {e}" )

    print ( "\n所有任务已完成！" )


if __name__ == "__main__" :
    start_time = time.time ( )
    main ( )
    print ( f"\n总耗时: {time.time ( ) - start_time:.2f} 秒" )