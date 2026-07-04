package com.museum.service;

import com.museum.entity.News;
import com.museum.repository.NewsRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import java.util.List;

@Service
public class NewsService {
    @Autowired
    private NewsRepository newsRepository;
    
    public List<News> findByMuseumId(Long museumId) {
        return newsRepository.findByMuseumIdOrderByCreateTimeDesc(museumId);
    }
    
    public News save(News news) {
        return newsRepository.save(news);
    }
    
    public void deleteById(Long id) {
        newsRepository.deleteById(id);
    }
}
