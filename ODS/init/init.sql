create table if not exists dim_products(
	product_key int,
	product_name varchar(512),
	category varchar(512),
	price int,
	constraint pk_products_product_name primary key (product_key)
);


create table dim_date(
	date_key int,
	full_date timestamp,
	year int,
	month int,
	day int,
	weekday int,
	constraint pk_dim_date_date_key primary key (date_key)
);


create table dim_device(
	device_key int,
	device_name varchar(64),
	constraint pk_dim_device_device_key primary key (device_key)
);

create table if not exists dim_users(
	user_key int,
	user_id varchar(512),
	user_name varchar(512),
	user_phone varchar(512) unique,
	sign_up_date_key int,
	sign_up_date timestamp,
	constraint pk_users_user_id primary key (user_key),
	constraint fk_dim_users_dim_date foreign key (sign_up_date_key) references dim_date(date_key)
);


create table if not exists fact_orders(
	order_id varchar(512),
	user_key int,
	device_key int,
	order_date_key int,
	order_time timestamp,
	total_price int,
	constraint pk_orders_order_id primary key (order_id),
	constraint fk_orders_users_user_id foreign key (user_key) references dim_users(user_key),
	constraint fk_orders_dim_device_device_key foreign key (device_key) references dim_device(device_key),
	constraint fk_orders_dim_date_date_key foreign key (order_date_key) references dim_date(date_key)
);


create table if not exists fact_ordered_products(
	order_id varchar(512),
	product_key int not null,
	user_key int not null,
	order_date_key int,
	quantity int not null,
	price_product int not null,
	total_price_product INT GENERATED ALWAYS AS (quantity * price_product) stored,
	constraint fk_ordered_products_products_product_name foreign key (product_key) references dim_products(product_key),
	constraint fk_ordered_products_orders_order_id foreign key (order_id) references fact_orders(order_id),
	constraint fk_ordered_products_dim_date_date_key foreign key (order_date_key) references dim_date(date_key)
);



INSERT INTO dim_products (product_key, product_name, category, price) VALUES
(1, 'iPhone 15 Pro', 'Điện thoại', 29990000),
(2, 'iPhone 15', 'Điện thoại', 22990000),
(3, 'iPhone 14', 'Điện thoại', 18990000),
(4, 'Samsung Galaxy S25 Ultra', 'Điện thoại', 31990000),
(5, 'Samsung Galaxy S25+', 'Điện thoại', 25990000),
(6, 'Samsung Galaxy S25', 'Điện thoại', 21990000),
(7, 'Xiaomi 14 Ultra', 'Điện thoại', 19990000),
(8, 'Xiaomi 14', 'Điện thoại', 15990000),
(9, 'Xiaomi 13T Pro', 'Điện thoại', 14990000),
(10, 'MacBook Air M2 13"', 'Laptop', 27990000),
(11, 'MacBook Air M3 13"', 'Laptop', 31990000),
(12, 'MacBook Pro M3 14"', 'Laptop', 44990000),
(13, 'MacBook Pro M3 16"', 'Laptop', 59990000),
(14, 'Dell XPS 13 Plus', 'Laptop', 38990000),
(15, 'Dell XPS 15', 'Laptop', 48990000),
(16, 'Lenovo ThinkPad X1 Carbon Gen 11', 'Laptop', 43990000),
(17, 'Lenovo Legion 5 Pro', 'Laptop', 37990000),
(18, 'ASUS ROG Strix G16', 'Laptop', 44990000),
(19, 'ASUS ZenBook 14 OLED', 'Laptop', 28990000),
(20, 'iPad Pro M2 11"', 'Tablet', 23990000),
(21, 'iPad Pro M2 12.9"', 'Tablet', 31990000),
(22, 'iPad Air 5', 'Tablet', 15990000),
(23, 'iPad 10', 'Tablet', 10990000),
(24, 'Samsung Galaxy Tab S9 Ultra', 'Tablet', 28990000),
(25, 'Samsung Galaxy Tab S9', 'Tablet', 19990000),
(26, 'Xiaomi Pad 6', 'Tablet', 8990000),
(27, 'AirPods Pro 2', 'Phụ kiện', 5490000),
(28, 'AirPods 3', 'Phụ kiện', 4290000),
(29, 'Apple Watch Ultra 2', 'Phụ kiện', 22990000),
(30, 'Apple Watch Series 9', 'Phụ kiện', 11990000),
(31, 'Samsung Galaxy Watch 6', 'Phụ kiện', 7990000),
(32, 'Samsung Galaxy Buds2 Pro', 'Phụ kiện', 3990000),
(33, 'Sony WH-1000XM5', 'Phụ kiện', 7990000),
(34, 'Sony WF-1000XM5', 'Phụ kiện', 5990000),
(35, 'Logitech MX Master 3S', 'Phụ kiện', 2490000),
(36, 'Logitech MX Keys S', 'Phụ kiện', 2890000),
(37, 'Razer BlackWidow V4 Pro', 'Phụ kiện', 4990000),
(38, 'Razer DeathAdder V3 Pro', 'Phụ kiện', 3990000),
(39, 'Anker PowerCore 20K PD', 'Phụ kiện', 1290000),
(40, 'Anker Nano II 65W', 'Phụ kiện', 990000),
(41, 'JBL Charge 5', 'Phụ kiện', 3990000),
(42, 'JBL Go 3', 'Phụ kiện', 790000),
(43, 'Samsung T7 Shield 1TB', 'Phụ kiện', 2490000),
(44, 'Samsung T9 2TB', 'Phụ kiện', 4990000),
(45, 'WD Black SN850X 1TB', 'Phụ kiện', 3190000),
(46, 'Kingston NV2 1TB', 'Phụ kiện', 1590000),
(47, 'LG UltraWide 34WN80C', 'Phụ kiện', 9990000),
(48, 'Samsung Odyssey G5 34"', 'Phụ kiện', 8990000),
(49, 'LG Gram 17"', 'Laptop', 36990000);



INSERT INTO dim_device(device_key,device_name) VALUES
(1,'mobile'),
(2,'desktop'),
(3,'tablet');





