package com.museum.entity;

import lombok.Data;
import javax.persistence.*;
import java.util.Date;

@Data
@Entity
@Table(name = "user")
public class User {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    
    @Column(nullable = false, unique = true)
    private String username;
    
    @Column(nullable = false)
    private String password;
    
    private String nickname;
    
    private String avatar;
    
    @Column(nullable = false)
    private String role;  // ADMIN, USER
    
    @Temporal(TemporalType.TIMESTAMP)
    private Date createTime = new Date();
}
