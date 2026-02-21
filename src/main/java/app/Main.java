package app;

import app.core.Consumer;
import app.core.Producer;
import app.core.Task;

import java.util.concurrent.ArrayBlockingQueue;
import java.util.concurrent.BlockingQueue;

public class Main {
    public static void main(String[] args) throws Exception {
        // Настройки (потом можно заменить на аргументы командной строки)
        int consumersCount = 4;   // сколько потоков-потребителей
        int tasksCount = 20;      // сколько задач всего
        int queueCapacity = 8;    // размер очереди (bounded buffer)

        // BlockingQueue — сердце Producer–Consumer.
        // ArrayBlockingQueue ограничена по размеру => producer может блокироваться на put().
        BlockingQueue<Task> queue = new ArrayBlockingQueue<>(queueCapacity);

        // 1) Запускаем consumers (фиксированное число потоков).
        Thread[] consumers = new Thread[consumersCount];
        for (int i = 0; i < consumersCount; i++) {
            consumers[i] = new Thread(new Consumer(i, queue), "consumer-" + i);
            consumers[i].start();
        }

        // 2) Producer: добавляем задачи и затем poison pills.
        // Здесь Producer выполняется в main-потоке (можно сделать отдельный Thread, но не обязательно).
        Producer.produceFakeTasks(queue, tasksCount, consumersCount);

        // 3) Ждём завершения всех consumer потоков
        for (Thread t : consumers) {
            t.join();
        }

        System.out.println("All done.");
    }
}