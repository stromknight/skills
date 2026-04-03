import pymysql
import pymysql.cursors
import sys

# ================= 配置区域 =================
DB_CONFIG = {
    'host': '127.0.0.1',      # 数据库IP
    'port': 3306,
    'user': 'agent_copy',     # 刚才授权的那个用户
    'password': '您的密码',
    'db': 'qingline_db',      # 数据库名
    'charset': 'utf8mb4',
    # 关键：允许执行多条语句
    'client_flag': pymysql.constants.CLIENT.MULTI_STATEMENTS
}

# SQL 模板 (其中的 {TOPIC_NUMBER} 会被动态替换)
SQL_TEMPLATE = """
START TRANSACTION;

-- 1. 参数设置
SET @source_id = 921124;
SET @target_topic_number = '{TOPIC_NUMBER}';  -- 动态替换点
SET @new_email = CONCAT(SUBSTRING(MD5(RAND()), 1, 10), '@qingline.net');

-- 2. 复制 user 表
INSERT INTO `user` (
    `real_name`, `nick_name`, `university_name`, `department`, `major`, `user_type`, 
    `phone`, `email`, `rank`, `university_id`, `avatar_url`, `student_number`, 
    `teacher_number`, `city`, `position`, `grade`, `gmt_created`, `gmt_modified`, 
    `creator_id`, `modified_id`, `identity_number`, `email_verified_at`, `is_deleted`, 
    `union_id`, `province`, `country`, `gender`, `verified`, `deleted_at`, 
    `register_channel`, `desc`, `current_account_id`, `author`
)
SELECT 
    `real_name`, `nick_name`, `university_name`, `department`, `major`, `user_type`, 
    `phone`, @new_email, `rank`, `university_id`, `avatar_url`, `student_number`, 
    `teacher_number`, `city`, `position`, `grade`, NOW(), NOW(), 
    `creator_id`, `modified_id`, `identity_number`, `email_verified_at`, `is_deleted`, 
    `union_id`, `province`, `country`, `gender`, `verified`, `deleted_at`, 
    `register_channel`, `desc`, `current_account_id`, `author`
FROM `user` WHERE `id` = @source_id;

SET @new_user_id = LAST_INSERT_ID();

-- 4. 复制 user_account 表
INSERT INTO `user_account` (
    `user_id`, `platform`, `account`, `password`, `status`, `gmt_created`, 
    `gmt_modified`, `access_token`, `token_expire_time`, `deleted_at`, `token`, `sub_account`
)
SELECT 
    @new_user_id, `platform`, @new_email, `password`, `status`, NOW(), 
    NOW(), `access_token`, `token_expire_time`, `deleted_at`, `token`, `sub_account`
FROM `user_account` WHERE `user_id` = @source_id LIMIT 1;

-- 5. 插入 Resource 权限
INSERT INTO `resource` (
    `user_id`, `course_id`, `role`, `scope`, `source`, `resource_id`, `source_id`, 
    `gmt_created`, `gmt_modified`, `deleted_at`, `course_teacher_id`, `resource_type`, `gmt_expired`
)
SELECT 
    @new_user_id, NULL, 'USER', 'TEACHER', 'INVITE', 
    t.library_id, t.library_id, NOW(), NOW(), NULL, NULL, 'LIBRARY', NULL
FROM `textbook` t WHERE t.topic_number = @target_topic_number LIMIT 1;

COMMIT;

-- 6. 输出结果验证 (提取您需要的字段)
SELECT 
    concat(@target_topic_number, ((SELECT book_name FROM textbook WHERE topic_number = @target_topic_number))) as '教材名',
    concat(
        @target_topic_number, 
        (SELECT book_name FROM textbook WHERE topic_number = @target_topic_number),
        ' Step1. 登录账号 登录网址：https://app.qingline.net/login/email 账号：', 
        @new_email, 
        ' 密码：QL20260101！ Step2:查看教材配套题库 题库网址：https://app.qingline.net/question-bank/detail?id=', 
        (SELECT library_id FROM textbook WHERE topic_number = @target_topic_number)
    ) as '单本书'
;
"""

def main(topic_number):
    connection = pymysql.connect(**DB_CONFIG)
    
    try:
        with connection.cursor() as cursor:
            # 替换 SQL 模板中的选题号
            sql = SQL_TEMPLATE.format(TOPIC_NUMBER=topic_number)
            
            # 执行
            cursor.execute(sql)
            
            # 遍历结果集，找到最后的 SELECT 输出
            while True:
                if cursor.description:
                    row = cursor.fetchone()
                    if row:
                        # 获取列名
                        cols = [col[0] for col in cursor.description]
                        result = dict(zip(cols, row))
                        
                        # 🎯 核心逻辑：如果找到了我们要的结果，直接打印并结束
                        if '单本书' in result:
                            print("\n" + "="*60)
                            print(f"✅ 执行成功！选题号: {topic_number}")
                            print("-" * 60)
                            print(result['单本书'])  # 只输出这段文本给您
                            print("="*60 + "\n")
                            return

                if not cursor.nextset():
                    break
                    
        connection.commit()

    except Exception as e:
        print(f"❌ 执行出错: {e}")
    finally:
        connection.close()

if __name__ == '__main__':
    # 允许通过命令行传参，或者交互式输入
    if len(sys.argv) > 1:
        t_num = sys.argv[1]
    else:
        # 如果没传参，默认提示输入
        t_num = input("请输入选题号 (Topic Number): ").strip()
    
    if t_num:
        main(t_num)
